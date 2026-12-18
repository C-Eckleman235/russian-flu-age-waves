"""Find the canvases that actually carry a weekly mortality table.

The first sweep searched for the table's caption, which also appears in each
issue's contents listing on its front page -- so about a third of the pages we
OCR'd were front pages. The table's own stub header, "Namen der Staedte", is
printed only in the table itself, never in the contents, so it targets the
right canvas directly. The German and foreign tables sit on facing pages, so a
hit's neighbour is taken as a candidate too.
"""
import json, re, sys, time
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, ".")
from kga_sweep import VOLUMES, SEARCH, S

STUB = '"Namen der Städte"'


def stub_hits(bsb: str) -> set[int]:
    try:
        r = S.get(SEARCH.format(bsb), params={"q": STUB}, timeout=120)
        if r.status_code != 200:
            return set()
        out = set()
        for res in r.json().get("resources", []):
            m = re.search(r"/canvas/(\d+)", res.get("on", ""))
            if m:
                out.add(int(m.group(1)))
        return out
    except Exception:
        return set()


def main():
    out = {}
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(stub_hits, bsb): (label, year, bsb)
                for label, year, bsb in VOLUMES}
        for f in futs:
            label, year, bsb = futs[f]
            hits = f.result()
            cand = set(hits)
            for c in hits:          # facing page carries the other table
                cand.add(c + 1)
            out[bsb] = {"label": label, "year": year,
                        "stub": sorted(hits), "candidates": sorted(cand)}
            print(f"{label:8} {year}  stub={len(hits):3}  candidates={len(cand):3}",
                  flush=True)
            time.sleep(0.2)
    json.dump(out, open("kga_weekly_targets.json", "w"), indent=1)
    print("\nTOTAL stub hits:", sum(len(v["stub"]) for v in out.values()))
    print("TOTAL candidates:", sum(len(v["candidates"]) for v in out.values()))


if __name__ == "__main__":
    main()
