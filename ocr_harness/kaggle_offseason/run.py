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

PAGES = json.loads(r'''[{"l":"1889_bsb11465141_332","v":"bsb11465141","p":332},{"l":"1889_bsb11465141_350","v":"bsb11465141","p":350},{"l":"1889_bsb11465141_364","v":"bsb11465141","p":364},{"l":"1889_bsb11465141_382","v":"bsb11465141","p":382},{"l":"1889_bsb11465141_392","v":"bsb11465141","p":392},{"l":"1889_bsb11465141_410","v":"bsb11465141","p":410},{"l":"1889_bsb11465142_6","v":"bsb11465142","p":6},{"l":"1889_bsb11465142_24","v":"bsb11465142","p":24},{"l":"1889_bsb11465142_42","v":"bsb11465142","p":42},{"l":"1889_bsb11465142_56","v":"bsb11465142","p":56},{"l":"1889_bsb11465142_70","v":"bsb11465142","p":70},{"l":"1889_bsb11465142_88","v":"bsb11465142","p":88},{"l":"1889_bsb11465142_120","v":"bsb11465142","p":120},{"l":"1889_bsb11465142_130","v":"bsb11465142","p":130},{"l":"1889_bsb11465142_144","v":"bsb11465142","p":144},{"l":"1889_bsb11465142_158","v":"bsb11465142","p":158},{"l":"1889_bsb11465142_172","v":"bsb11465142","p":172},{"l":"1889_bsb11465142_182","v":"bsb11465142","p":182},{"l":"1889_bsb11465142_192","v":"bsb11465142","p":192},{"l":"1889_bsb11465142_206","v":"bsb11465142","p":206},{"l":"1889_bsb11465142_214","v":"bsb11465142","p":214},{"l":"1889_bsb11465142_228","v":"bsb11465142","p":228},{"l":"1889_bsb11465142_260","v":"bsb11465142","p":260},{"l":"1889_bsb11465142_274","v":"bsb11465142","p":274},{"l":"1889_bsb11465142_286","v":"bsb11465142","p":286},{"l":"1890_bsb11465144_308","v":"bsb11465144","p":308},{"l":"1890_bsb11465144_328","v":"bsb11465144","p":328},{"l":"1890_bsb11465144_344","v":"bsb11465144","p":344},{"l":"1890_bsb11465144_364","v":"bsb11465144","p":364},{"l":"1890_bsb11465144_384","v":"bsb11465144","p":384},{"l":"1890_bsb11465144_404","v":"bsb11465144","p":404},{"l":"1890_bsb11465145_6","v":"bsb11465145","p":6},{"l":"1890_bsb11465145_22","v":"bsb11465145","p":22},{"l":"1890_bsb11465145_42","v":"bsb11465145","p":42},{"l":"1890_bsb11465145_58","v":"bsb11465145","p":58},{"l":"1890_bsb11465145_70","v":"bsb11465145","p":70},{"l":"1890_bsb11465145_86","v":"bsb11465145","p":86},{"l":"1890_bsb11465145_106","v":"bsb11465145","p":106},{"l":"1890_bsb11465145_118","v":"bsb11465145","p":118},{"l":"1890_bsb11465145_130","v":"bsb11465145","p":130},{"l":"1890_bsb11465145_142","v":"bsb11465145","p":142},{"l":"1890_bsb11465145_158","v":"bsb11465145","p":158},{"l":"1890_bsb11465145_178","v":"bsb11465145","p":178},{"l":"1890_bsb11465145_190","v":"bsb11465145","p":190},{"l":"1890_bsb11465145_202","v":"bsb11465145","p":202},{"l":"1890_bsb11465145_214","v":"bsb11465145","p":214},{"l":"1890_bsb11465145_234","v":"bsb11465145","p":234},{"l":"1890_bsb11465145_246","v":"bsb11465145","p":246},{"l":"1890_bsb11465145_262","v":"bsb11465145","p":262},{"l":"1890_bsb11465145_278","v":"bsb11465145","p":278},{"l":"1891_bsb11465146_328","v":"bsb11465146","p":328},{"l":"1891_bsb11465146_338","v":"bsb11465146","p":338},{"l":"1891_bsb11465146_350","v":"bsb11465146","p":350},{"l":"1891_bsb11465146_368","v":"bsb11465146","p":368},{"l":"1891_bsb11465146_380","v":"bsb11465146","p":380},{"l":"1891_bsb11465146_394","v":"bsb11465146","p":394},{"l":"1891_bsb11465146_406","v":"bsb11465146","p":406},{"l":"1891_bsb11465147_6","v":"bsb11465147","p":6},{"l":"1891_bsb11465147_26","v":"bsb11465147","p":26},{"l":"1891_bsb11465147_38","v":"bsb11465147","p":38},{"l":"1891_bsb11465147_54","v":"bsb11465147","p":54},{"l":"1891_bsb11465147_70","v":"bsb11465147","p":70},{"l":"1891_bsb11465147_90","v":"bsb11465147","p":90},{"l":"1891_bsb11465147_102","v":"bsb11465147","p":102},{"l":"1891_bsb11465147_114","v":"bsb11465147","p":114},{"l":"1891_bsb11465147_130","v":"bsb11465147","p":130},{"l":"1891_bsb11465147_146","v":"bsb11465147","p":146},{"l":"1891_bsb11465147_166","v":"bsb11465147","p":166},{"l":"1891_bsb11465147_182","v":"bsb11465147","p":182},{"l":"1891_bsb11465147_198","v":"bsb11465147","p":198},{"l":"1891_bsb11465147_214","v":"bsb11465147","p":214},{"l":"1891_bsb11465147_234","v":"bsb11465147","p":234},{"l":"1891_bsb11465147_250","v":"bsb11465147","p":250},{"l":"1891_bsb11465147_266","v":"bsb11465147","p":266},{"l":"1891_bsb11465147_282","v":"bsb11465147","p":282},{"l":"1891_bsb11465147_302","v":"bsb11465147","p":302},{"l":"1892_bsb11465148_354","v":"bsb11465148","p":354},{"l":"1892_bsb11465148_370","v":"bsb11465148","p":370},{"l":"1892_bsb11465148_386","v":"bsb11465148","p":386},{"l":"1892_bsb11465148_402","v":"bsb11465148","p":402},{"l":"1892_bsb11465148_418","v":"bsb11465148","p":418},{"l":"1892_bsb11465148_434","v":"bsb11465148","p":434},{"l":"1892_bsb11465148_450","v":"bsb11465148","p":450},{"l":"1892_bsb11465148_466","v":"bsb11465148","p":466},{"l":"1892_bsb11465148_486","v":"bsb11465148","p":486},{"l":"1892_bsb11465148_502","v":"bsb11465148","p":502},{"l":"1892_bsb11465149_6","v":"bsb11465149","p":6},{"l":"1892_bsb11465149_22","v":"bsb11465149","p":22},{"l":"1892_bsb11465149_46","v":"bsb11465149","p":46},{"l":"1892_bsb11465149_62","v":"bsb11465149","p":62},{"l":"1892_bsb11465149_82","v":"bsb11465149","p":82},{"l":"1892_bsb11465149_102","v":"bsb11465149","p":102},{"l":"1892_bsb11465149_134","v":"bsb11465149","p":134},{"l":"1892_bsb11465149_158","v":"bsb11465149","p":158},{"l":"1892_bsb11465149_182","v":"bsb11465149","p":182},{"l":"1892_bsb11465149_214","v":"bsb11465149","p":214},{"l":"1892_bsb11465149_246","v":"bsb11465149","p":246},{"l":"1892_bsb11465149_282","v":"bsb11465149","p":282},{"l":"1892_bsb11465149_326","v":"bsb11465149","p":326},{"l":"1892_bsb11465149_366","v":"bsb11465149","p":366},{"l":"1892_bsb11465149_406","v":"bsb11465149","p":406},{"l":"1892_bsb11465149_446","v":"bsb11465149","p":446},{"l":"1893_bsb11465150_340","v":"bsb11465150","p":340},{"l":"1893_bsb11465150_356","v":"bsb11465150","p":356},{"l":"1893_bsb11465150_376","v":"bsb11465150","p":376},{"l":"1893_bsb11465150_396","v":"bsb11465150","p":396},{"l":"1893_bsb11465150_420","v":"bsb11465150","p":420},{"l":"1893_bsb11465150_436","v":"bsb11465150","p":436},{"l":"1893_bsb11465150_452","v":"bsb11465150","p":452},{"l":"1893_bsb11465150_468","v":"bsb11465150","p":468},{"l":"1893_bsb11465150_488","v":"bsb11465150","p":488},{"l":"1893_bsb11465150_520","v":"bsb11465150","p":520},{"l":"1893_bsb11465151_6","v":"bsb11465151","p":6},{"l":"1893_bsb11465151_38","v":"bsb11465151","p":38},{"l":"1893_bsb11465151_58","v":"bsb11465151","p":58},{"l":"1893_bsb11465151_78","v":"bsb11465151","p":78},{"l":"1893_bsb11465151_102","v":"bsb11465151","p":102},{"l":"1893_bsb11465151_126","v":"bsb11465151","p":126},{"l":"1893_bsb11465151_178","v":"bsb11465151","p":178},{"l":"1893_bsb11465151_202","v":"bsb11465151","p":202},{"l":"1893_bsb11465151_226","v":"bsb11465151","p":226},{"l":"1893_bsb11465151_250","v":"bsb11465151","p":250},{"l":"1893_bsb11465151_274","v":"bsb11465151","p":274},{"l":"1893_bsb11465151_298","v":"bsb11465151","p":298},{"l":"1893_bsb11465151_322","v":"bsb11465151","p":322},{"l":"1893_bsb11465151_346","v":"bsb11465151","p":346},{"l":"1894_bsb11465154_350","v":"bsb11465154","p":350},{"l":"1894_bsb11465154_366","v":"bsb11465154","p":366},{"l":"1894_bsb11465154_382","v":"bsb11465154","p":382},{"l":"1894_bsb11465154_398","v":"bsb11465154","p":398},{"l":"1894_bsb11465154_414","v":"bsb11465154","p":414},{"l":"1894_bsb11465154_434","v":"bsb11465154","p":434},{"l":"1894_bsb11465154_450","v":"bsb11465154","p":450},{"l":"1894_bsb11465155_22","v":"bsb11465155","p":22},{"l":"1894_bsb11465155_38","v":"bsb11465155","p":38},{"l":"1894_bsb11465155_58","v":"bsb11465155","p":58},{"l":"1894_bsb11465155_102","v":"bsb11465155","p":102},{"l":"1894_bsb11465155_122","v":"bsb11465155","p":122},{"l":"1894_bsb11465155_142","v":"bsb11465155","p":142},{"l":"1894_bsb11465155_162","v":"bsb11465155","p":162},{"l":"1894_bsb11465155_182","v":"bsb11465155","p":182},{"l":"1894_bsb11465155_206","v":"bsb11465155","p":206},{"l":"1894_bsb11465155_230","v":"bsb11465155","p":230},{"l":"1894_bsb11465155_246","v":"bsb11465155","p":246},{"l":"1894_bsb11465155_270","v":"bsb11465155","p":270},{"l":"1894_bsb11465155_286","v":"bsb11465155","p":286},{"l":"1894_bsb11465155_310","v":"bsb11465155","p":310},{"l":"1894_bsb11465155_350","v":"bsb11465155","p":350},{"l":"1894_bsb11465155_366","v":"bsb11465155","p":366},{"l":"1894_bsb11465155_386","v":"bsb11465155","p":386},{"l":"1896_bsb11787802_19","v":"bsb11787802","p":19},{"l":"1896_bsb11787802_141","v":"bsb11787802","p":141},{"l":"1896_bsb11787802_261","v":"bsb11787802","p":261},{"l":"1896_bsb11787802_285","v":"bsb11787802","p":285},{"l":"1896_bsb11787802_333","v":"bsb11787802","p":333},{"l":"1896_bsb11787802_405","v":"bsb11787802","p":405},{"l":"1896_bsb11787802_421","v":"bsb11787802","p":421},{"l":"1896_bsb11787802_461","v":"bsb11787802","p":461},{"l":"1896_bsb11787802_489","v":"bsb11787802","p":489}]''')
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
