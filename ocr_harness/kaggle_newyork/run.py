"""Read the New York strips on Kaggle's free T4s. The strips come from a private dataset; each is one table,
so the page-layout step is switched off and the reader is told it is a table. One file per strip is written as it finishes."""
import glob, json, os, pathlib, subprocess, sys, time

SRC = pathlib.Path("/tmp/strips")
OUT = pathlib.Path("/kaggle/working/out"); OUT.mkdir(parents=True, exist_ok=True)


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


def strips():
    found = {os.path.basename(f): f for f in glob.glob("/kaggle/input/**/*.png", recursive=True) + glob.glob(str(SRC / "*.png"))}
    if not found:
        import zipfile
        for z in glob.glob("/kaggle/input/**/*.zip", recursive=True):
            zipfile.ZipFile(z).extractall(SRC)
        found = {os.path.basename(f): f for f in glob.glob(str(SRC / "*.png"))}
    return [found[k] for k in sorted(found)]


def worker(shard, nshard):
    from paddleocr import PaddleOCRVL
    pipe = PaddleOCRVL()
    mine = strips()[shard::nshard]
    print(f"[{shard}] {len(mine)} strips", flush=True)
    for n, f in enumerate(mine, 1):
        dest = OUT / (pathlib.Path(f).stem + ".json")
        if dest.exists():
            continue
        t = time.time(); o = {}
        for how, kw in (("table", dict(use_layout_detection=False, prompt_label="table")), ("page", {})):
            try:
                r = list(pipe.predict(f, **kw)); m = r[0].markdown if r else {}
                o[how] = m.get("markdown_texts", "") if isinstance(m, dict) else str(m)
            except Exception as e:
                o[how] = ""; print(f"[{shard}] FAIL {how} {dest.stem}: {type(e).__name__}: {e}", flush=True)
        dest.write_text(json.dumps(o), encoding="utf-8")
        print(f"[{shard}] {n}/{len(mine)} {dest.stem} {time.time()-t:.0f}s {len(o['table'])} {len(o['page'])} chars", flush=True)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        worker(int(sys.argv[1]), int(sys.argv[2]))
    else:
        setup(); print(len(strips()), 'strips', flush=True)
        ngpu = len(subprocess.run(["nvidia-smi", "-L"], capture_output=True, text=True)
                   .stdout.strip().splitlines())
        ncpu = os.cpu_count() or 2
        # one worker per GPU, but never fewer than ~2 cores each
        n = max(1, min(ngpu, ncpu // 2))
        print(f"{ngpu} GPU(s), {ncpu} CPU(s) -> {n} worker(s)", flush=True)
        procs = [subprocess.Popen([sys.executable, __file__, str(i), str(n)],
                                  env={**os.environ, "CUDA_VISIBLE_DEVICES": str(i)})
                 for i in range(n)]
        end = time.time() + 6 * 3600        # one hung page must not eat the session
        for p in procs:
            try: p.wait(timeout=max(1, end - time.time()))
            except subprocess.TimeoutExpired: p.kill(); print("KILLED hung worker", flush=True)
        done = len(list(OUT.glob("*.json")))
        print(f"DONE {done}/{len(strips())} strips", flush=True)
