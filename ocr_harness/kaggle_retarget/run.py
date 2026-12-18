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

PAGES = json.loads(r'''[{"l":"1889_bsb11465141_22","v":"bsb11465141","p":22},{"l":"1889_bsb11465141_54","v":"bsb11465141","p":54},{"l":"1889_bsb11465141_156","v":"bsb11465141","p":156},{"l":"1889_bsb11465141_351","v":"bsb11465141","p":351},{"l":"1889_bsb11465141_383","v":"bsb11465141","p":383},{"l":"1889_bsb11465141_393","v":"bsb11465141","p":393},{"l":"1889_bsb11465141_411","v":"bsb11465141","p":411},{"l":"1889_bsb11465142_302","v":"bsb11465142","p":302},{"l":"1889_bsb11465142_315","v":"bsb11465142","p":315},{"l":"1889_bsb11465142_412","v":"bsb11465142","p":412},{"l":"1890_bsb11465144_32","v":"bsb11465144","p":32},{"l":"1890_bsb11465144_98","v":"bsb11465144","p":98},{"l":"1890_bsb11465144_345","v":"bsb11465144","p":345},{"l":"1890_bsb11465145_298","v":"bsb11465145","p":298},{"l":"1890_bsb11465145_388","v":"bsb11465145","p":388},{"l":"1891_bsb11465146_42","v":"bsb11465146","p":42},{"l":"1891_bsb11465146_339","v":"bsb11465146","p":339},{"l":"1891_bsb11465146_351","v":"bsb11465146","p":351},{"l":"1891_bsb11465146_369","v":"bsb11465146","p":369},{"l":"1891_bsb11465147_318","v":"bsb11465147","p":318},{"l":"1891_bsb11465147_334","v":"bsb11465147","p":334},{"l":"1892_bsb11465148_52","v":"bsb11465148","p":52},{"l":"1892_bsb11465148_136","v":"bsb11465148","p":136},{"l":"1892_bsb11465149_470","v":"bsb11465149","p":470},{"l":"1892_bsb11465149_554","v":"bsb11465149","p":554},{"l":"1893_bsb11465150_28","v":"bsb11465150","p":28},{"l":"1893_bsb11465150_44","v":"bsb11465150","p":44},{"l":"1893_bsb11465150_60","v":"bsb11465150","p":60},{"l":"1893_bsb11465150_72","v":"bsb11465150","p":72},{"l":"1893_bsb11465150_88","v":"bsb11465150","p":88},{"l":"1893_bsb11465150_104","v":"bsb11465150","p":104},{"l":"1893_bsb11465150_136","v":"bsb11465150","p":136},{"l":"1893_bsb11465150_152","v":"bsb11465150","p":152},{"l":"1893_bsb11465150_168","v":"bsb11465150","p":168},{"l":"1893_bsb11465150_204","v":"bsb11465150","p":204},{"l":"1893_bsb11465150_220","v":"bsb11465150","p":220},{"l":"1893_bsb11465150_236","v":"bsb11465150","p":236},{"l":"1893_bsb11465150_256","v":"bsb11465150","p":256},{"l":"1893_bsb11465150_272","v":"bsb11465150","p":272},{"l":"1893_bsb11465150_288","v":"bsb11465150","p":288},{"l":"1893_bsb11465150_304","v":"bsb11465150","p":304},{"l":"1893_bsb11465150_324","v":"bsb11465150","p":324},{"l":"1893_bsb11465151_394","v":"bsb11465151","p":394},{"l":"1893_bsb11465151_414","v":"bsb11465151","p":414},{"l":"1893_bsb11465151_430","v":"bsb11465151","p":430},{"l":"1893_bsb11465151_446","v":"bsb11465151","p":446},{"l":"1893_bsb11465151_466","v":"bsb11465151","p":466},{"l":"1893_bsb11465151_482","v":"bsb11465151","p":482},{"l":"1893_bsb11465151_498","v":"bsb11465151","p":498},{"l":"1894_bsb11465154_42","v":"bsb11465154","p":42},{"l":"1894_bsb11465154_58","v":"bsb11465154","p":58},{"l":"1894_bsb11465154_70","v":"bsb11465154","p":70},{"l":"1894_bsb11465154_86","v":"bsb11465154","p":86},{"l":"1894_bsb11465154_102","v":"bsb11465154","p":102},{"l":"1894_bsb11465154_118","v":"bsb11465154","p":118},{"l":"1894_bsb11465154_134","v":"bsb11465154","p":134},{"l":"1894_bsb11465154_150","v":"bsb11465154","p":150},{"l":"1894_bsb11465154_166","v":"bsb11465154","p":166},{"l":"1894_bsb11465154_186","v":"bsb11465154","p":186},{"l":"1894_bsb11465154_218","v":"bsb11465154","p":218},{"l":"1894_bsb11465154_234","v":"bsb11465154","p":234},{"l":"1894_bsb11465154_250","v":"bsb11465154","p":250},{"l":"1894_bsb11465154_266","v":"bsb11465154","p":266},{"l":"1894_bsb11465154_282","v":"bsb11465154","p":282},{"l":"1894_bsb11465154_298","v":"bsb11465154","p":298},{"l":"1894_bsb11465154_318","v":"bsb11465154","p":318},{"l":"1894_bsb11465154_334","v":"bsb11465154","p":334},{"l":"1894_bsb11465154_399","v":"bsb11465154","p":399},{"l":"1894_bsb11465154_451","v":"bsb11465154","p":451},{"l":"1894_bsb11465155_402","v":"bsb11465155","p":402},{"l":"1894_bsb11465155_418","v":"bsb11465155","p":418},{"l":"1894_bsb11465155_434","v":"bsb11465155","p":434},{"l":"1894_bsb11465155_454","v":"bsb11465155","p":454},{"l":"1894_bsb11465155_470","v":"bsb11465155","p":470},{"l":"1894_bsb11465155_490","v":"bsb11465155","p":490},{"l":"1894_bsb11465155_502","v":"bsb11465155","p":502},{"l":"1895_bsb11465156_86","v":"bsb11465156","p":86},{"l":"1895_bsb11465156_102","v":"bsb11465156","p":102}]''')
OUT = pathlib.Path("/kaggle/working/out"); OUT.mkdir(parents=True, exist_ok=True)
IIIF = "https://api.digitale-sammlungen.de/iiif/image/v2/{v}_{p:05d}/full/full/0/default.jpg"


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
            img.write_bytes(requests.get(IIIF.format(v=pg["v"], p=pg["p"]), timeout=180).content)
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
        for p in procs:
            p.wait()
        done = len(list(OUT.glob("*.md")))
        print(f"DONE {done}/{len(PAGES)} pages", flush=True)
