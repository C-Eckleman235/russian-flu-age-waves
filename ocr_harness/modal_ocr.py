"""KGA table OCR on Modal.

Three things learned the hard way, all encoded here:

1. **CPU starvation, not the GPU, was the bottleneck.** With Modal's default CPU
   allocation a single page did not finish in 30 minutes on an L40S. With
   `cpu=8` the same page takes 63.7 s. PaddleOCR-VL does heavy CPU-side work
   (layout detection, resizing a 2176x3080 scan, postprocessing) and will sit
   idle on the GPU without cores to feed it.

2. **`predict([a, b])` does not batch.** Two pages took 122.0 s against 63.7 s
   for one: purely sequential. So the L40S's idle compute cannot be recovered
   that way, and throughput has to come from running more containers.

3. **Results are returned to the caller, not left on the container.** Losing a
   worker costs one page. (The Colab run died with 35 pages on its scratch disk
   and we got none of them.)

Because there is no batching, cost per page is set by $/hour divided by speed,
and the L40S is the *worst* value of the options measured: 3.3x the price of a
T4 for 2.04x the speed. Parallel cheap GPUs beat one fast one.

  modal run modal_ocr.py --limit 2            # smoke test
  modal run modal_ocr.py --workers 6          # all 35
  KGA_GPU=L40S modal run modal_ocr.py         # when wall-clock matters more
"""
import json
import os
import pathlib
import time

import modal

GPU = os.environ.get("KGA_GPU", "T4")

image = (
    modal.Image.debian_slim(python_version="3.11")
    .apt_install("libgl1", "libglib2.0-0", "libgomp1", "libsm6", "libxext6")
    .pip_install(
        "paddlepaddle-gpu==3.3.1",
        extra_index_url="https://www.paddlepaddle.org.cn/packages/stable/cu126/",
    )
    .pip_install("paddleocr==3.8.0", "paddlex[ocr]==3.8.0", "requests")
    .env({"PADDLE_PDX_CACHE_HOME": "/models", "PADDLE_PDX_MODEL_SOURCE": "huggingface"})
)

app = modal.App("kga-ocr")
models_vol = modal.Volume.from_name("kga-models", create_if_missing=True)

IIIF = "https://api.digitale-sammlungen.de/iiif/image/v2/{v}_{p:05d}/full/full/0/default.jpg"


@app.cls(
    image=image,
    gpu=GPU,
    cpu=8.0,              # the fix: without this the GPU starves
    memory=16384,
    volumes={"/models": models_vol},
    timeout=900,
    max_containers=8,
    scaledown_window=120,
)
class OCR:
    @modal.enter()
    def load(self):
        from paddleocr import PaddleOCRVL
        t = time.time()
        self.pipe = PaddleOCRVL()
        print(f"pipeline ready in {time.time()-t:.1f}s", flush=True)

    @modal.method()
    def one(self, page: dict):
        import requests
        t0 = time.time()
        dest = pathlib.Path(f"/tmp/{page['label']}.jpg")
        r = requests.get(IIIF.format(v=page["volume"], p=page["page"]), timeout=180)
        r.raise_for_status()
        dest.write_bytes(r.content)
        t_fetch = time.time() - t0

        t1 = time.time()
        res = list(self.pipe.predict(str(dest)))
        t_ocr = time.time() - t1

        md = getattr(res[0], "markdown", None) if res else None
        if isinstance(md, dict):
            text = json.dumps({"markdown_texts": md.get("markdown_texts", "")})
        elif isinstance(md, str):
            text = md
        else:
            text = json.dumps({"repr": str(res[:1])})
        print(f"{page['label']}: fetch {t_fetch:.1f}s ocr {t_ocr:.1f}s "
              f"{len(text)} chars", flush=True)
        return {"label": page["label"], "text": text,
                "fetch_s": round(t_fetch, 1), "ocr_s": round(t_ocr, 1)}


@app.local_entrypoint()
def main(limit: int = 0, pagelist: str = "kga_pagelist.json", out: str = "runs/modal"):
    raw = json.loads(pathlib.Path(pagelist).read_text(encoding="utf-8"))
    pages = [{"label": f"{r['year']}_{r['id']}_{r['page']}",
              "volume": r["id"], "page": r["page"]} for r in raw]
    if limit:
        pages = pages[:limit]

    out_dir = pathlib.Path(out); out_dir.mkdir(parents=True, exist_ok=True)
    pages = [p for p in pages if not (out_dir / f"{p['label']}.md").exists()]
    print(f"{len(pages)} page(s) to do on {GPU}")

    # return_exceptions=True matters: without it the first page to hit its
    # timeout raises and aborts the whole map, taking every page still queued
    # with it. One 35-page run lost its last six that way.
    t0, times, bad = time.time(), [], 0
    for r in OCR().one.map(pages, order_outputs=False, return_exceptions=True):
        if isinstance(r, Exception):
            bad += 1
            print(f"  FAILED: {type(r).__name__}")
            continue
        (out_dir / f"{r['label']}.md").write_text(r["text"], encoding="utf-8")
        times.append(r["ocr_s"])
        print(f"  saved {r['label']}  ocr {r['ocr_s']}s", flush=True)
    if bad:
        print(f"{bad} page(s) failed; rerun to retry just those")
    wall = time.time() - t0
    if times:
        times.sort()
        print(f"\n{len(times)} pages, wall {wall/60:.1f} min, "
              f"median {times[len(times)//2]:.1f}s/page, "
              f"GPU-seconds {sum(times):.0f}")
