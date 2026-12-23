"""OCR the KGA foreign-cities weekly tables on Kaggle's free T4s.

Kaggle gives 30 GPU-hours a week at no cost, which suits this half of the job.
Two cautions encoded here:
  * Kaggle VMs are CPU-poor relative to the GPU, and this pipeline starves
    without cores -- on Modal, too little CPU turned a 64s page into >900s. So
    the script shards across GPUs only while cores remain to feed them.
  * Output is written per page and the script skips what already exists, so a
    session that hits the 12h ceiling can be resumed by re-pushing.
"""
import json, os, pathlib, subprocess, sys, time

PAGES = [{"l": "M_1886_bsb11465138_112", "v": "bsb11465138", "p": 112, "s": "full"}, {"l": "M_1886_bsb11465138_120", "v": "bsb11465138", "p": 120, "s": "full"}, {"l": "M_1892_bsb11465150_522", "v": "bsb11465150", "p": 522, "s": "full"}, {"l": "M_1893_bsb11465154_214", "v": "bsb11465154", "p": 214, "s": "full"}, {"l": "M_1893_bsb11465154_432", "v": "bsb11465154", "p": 432, "s": "full"}, {"l": "M_1885_bsb11465136_316", "v": "bsb11465136", "p": 316, "s": "full"}, {"l": "W_1889_bsb11465141_364__s1700", "v": "bsb11465141", "p": 364, "s": "1700,"}, {"l": "W_1889_bsb11465141_364__full", "v": "bsb11465141", "p": 364, "s": "full"}, {"l": "W_1889_bsb11465142_120__s1700", "v": "bsb11465142", "p": 120, "s": "1700,"}, {"l": "W_1889_bsb11465142_120__full", "v": "bsb11465142", "p": 120, "s": "full"}, {"l": "W_1889_bsb11465142_70__s1700", "v": "bsb11465142", "p": 70, "s": "1700,"}, {"l": "W_1889_bsb11465142_70__full", "v": "bsb11465142", "p": 70, "s": "full"}, {"l": "W_1891_bsb11465147_6__s1700", "v": "bsb11465147", "p": 6, "s": "1700,"}, {"l": "W_1891_bsb11465147_6__full", "v": "bsb11465147", "p": 6, "s": "full"}, {"l": "W_1893_bsb11465151_274__s1700", "v": "bsb11465151", "p": 274, "s": "1700,"}, {"l": "W_1893_bsb11465151_274__full", "v": "bsb11465151", "p": 274, "s": "full"}]
OUT = pathlib.Path("/kaggle/working/out"); OUT.mkdir(parents=True, exist_ok=True)
IIIF = "https://api.digitale-sammlungen.de/iiif/image/v2/{v}_{p:05d}/full/{s}/0/default.jpg"


def setup():
    if pathlib.Path("/kaggle/working/.deps").exists():
        return
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "paddlepaddle-gpu==3.3.1",
                    "-i", "https://www.paddlepaddle.org.cn/packages/stable/cu126/"], check=True)
    subprocess.run([sys.executable, "-m", "pip", "install", "-q",
                    "paddleocr==3.8.0", "paddlex[ocr]==3.8.0"], check=True)
    # paddlex hard-imports modelscope at module scope, which imports torch, and
    # installing paddle leaves the preinstalled torch linked against an older
    # nccl: "libtorch_cuda.so: undefined symbol: ncclCommWindowDeregister".
    # Uninstalling modelscope does not work (the import is not optional).
    # This bit Colab first; the first Kaggle run died the same way.
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-U",
                    "nvidia-nccl-cu12"], check=False)
    import importlib
    try:
        importlib.import_module("paddleocr")
    except Exception as e:
        print(f"import check FAILED after install: {e}", flush=True)
        raise
    pathlib.Path("/kaggle/working/.deps").write_text("ok")


def worker(shard, nshard):
    import requests
    from paddleocr import PaddleOCRVL
    pipe = PaddleOCRVL()
    mine = [p for i, p in enumerate(PAGES) if i % nshard == shard]
    print(f"[{shard}] {len(mine)} pages", flush=True)
    for n, pg in enumerate(mine, 1):
        dest = OUT / f"{pg['l']}.md"
        if dest.exists():
            continue
        try:
            img = pathlib.Path(f"/tmp/{pg['l']}.jpg")
            img.write_bytes(requests.get(IIIF.format(v=pg["v"], p=pg["p"], s=pg["s"]), timeout=180).content)
            t = time.time()
            res = list(pipe.predict(str(img)))
            md = getattr(res[0], "markdown", None) if res else None
            text = json.dumps({"markdown_texts": md.get("markdown_texts", "")}) \
                   if isinstance(md, dict) else (md if isinstance(md, str) else "{}")
            dest.write_text(text, encoding="utf-8")
            print(f"[{shard}] {n}/{len(mine)} {pg['l']} {time.time()-t:.0f}s "
                  f"{len(text)} chars", flush=True)
            img.unlink(missing_ok=True)
        except Exception as e:
            print(f"[{shard}] FAIL {pg['l']}: {type(e).__name__}: {e}", flush=True)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        worker(int(sys.argv[1]), int(sys.argv[2]))
    else:
        setup()
        ngpu = len(subprocess.run(["nvidia-smi", "-L"], capture_output=True, text=True)
                   .stdout.strip().splitlines())
        ncpu = os.cpu_count() or 2
        # one worker per GPU, but never fewer than ~2 cores each
        n = max(1, min(ngpu, ncpu // 2))
        print(f"{ngpu} GPU(s), {ncpu} CPU(s) -> {n} worker(s)", flush=True)
        procs = [subprocess.Popen([sys.executable, __file__, str(i), str(n)],
                                  env={**os.environ, "CUDA_VISIBLE_DEVICES": str(i)})
                 for i in range(n)]
        end = time.time() + 5400        # one hung page must not eat the session
        for p in procs:
            try: p.wait(timeout=max(1, end - time.time()))
            except subprocess.TimeoutExpired: p.kill(); print("KILLED hung worker", flush=True)
        done = len(list(OUT.glob("*.md")))
        print(f"DONE {done}/{len(PAGES)} pages", flush=True)
