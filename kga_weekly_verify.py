"""Verify each candidate canvas against BSB's own OCR before spending GPU on it.

The stub-header search has perfect precision but about 72 per cent recall; its
immediate neighbours recover most of the rest, at the cost of pulling in some
front pages. BSB serves per-page OCR text for free, so every candidate can be
checked -- and its week dated -- before any re-OCR, which is the difference
between a targeted run and paying to read contents listings again.
"""
import json, re, sys, time
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, ".")
from kga_sweep import page_text

CAP = re.compile(r"(deut\w*chen St\w*dten|St\w*dten des Auslandes)", re.I)
# "5. Woche vom 27. Jan. bis 2. Febr. 1889" -- months are freely abbreviated,
# and BSB's OCR breaks the stub header across lines, so neither the full month
# name nor the contiguous phrase can be required.
WOCHE = re.compile(
    r"(\d{1,2})\.\s*Woche\s+vom\s+(\d{1,2})\.?\s*([A-Za-z\u00e4\u00fc\u00f6]{3,9})?\.?\s*"
    r"(?:bis|b1s)\s*(\d{1,2})\.?\s*([A-Za-z\u00e4\u00fc\u00f6]{3,9})\.?\s*(18\d\d)", re.I)
STUBTXT = re.compile(r"Namen\b.{0,80}?\bSt\w*dte", re.I | re.S)
FRONT = re.compile(r"Abonnements|Julius Springer in Berlin", re.I)
MONTHS = {"jan": 1, "feb": 2, "mar": 3, "m\u00e4r": 3, "mrz": 3, "apr": 4,
          "mai": 5, "jun": 6, "jul": 7, "aug": 8, "sep": 9, "okt": 10,
          "nov": 11, "dez": 12}


def _month(tok):
    if not tok:
        return None
    t = tok.lower()[:3]
    return MONTHS.get(t)


def check(args):
    bsb, canv = args
    t = page_text(bsb, canv)
    if not t:
        return bsb, canv, None
    caps = CAP.findall(t)
    kinds = sorted({"AUS" if "usland" in c.lower() else "GER" for c in caps})
    stub = bool(STUBTXT.search(t))
    front = bool(FRONT.search(t))
    m = WOCHE.search(t)
    week = int(m.group(1)) if m else None
    mon = _month(m.group(5)) if m else None       # month the week ENDS in
    mon0 = _month(m.group(3)) if m else None
    year = int(m.group(6)) if m else None
    # A table page carries the caption and the week line; a front page carries
    # the caption only inside its contents listing, and no week line.
    table = bool(kinds) and (stub or week is not None) and not front
    return bsb, canv, {"kinds": kinds, "stub": stub, "front": front,
                       "week": week, "month": mon, "month_start": mon0,
                       "year": year, "table": table, "chars": len(t)}


def main():
    tg = json.load(open("kga_weekly_targets.json"))
    idx = {v["id"]: v for v in json.load(open("kga_weekly_index.json"))}
    jobs = []
    for bsb, v in tg.items():
        seeds = set(v["stub"])
        if bsb in idx:
            seeds |= set(idx[bsb]["german_pages"]) | set(idx[bsb]["foreign_pages"])
        cand = set()
        for c in seeds:
            cand |= {c - 1, c, c + 1}
        jobs += [(bsb, c) for c in sorted(cand) if c > 0]
    print(f"checking {len(jobs)} candidate canvases", flush=True)
    out, done = {}, 0
    with ThreadPoolExecutor(max_workers=6) as ex:
        for bsb, canv, info in ex.map(check, jobs):
            out.setdefault(bsb, {})[str(canv)] = info
            done += 1
            if done % 200 == 0:
                print(f"  {done}/{len(jobs)}", flush=True)
    json.dump(out, open("kga_weekly_verified.json", "w"), indent=1)
    tbl = sum(1 for b in out.values() for i in b.values() if i and i["table"])
    print(f"\nreal table pages: {tbl} of {len(jobs)} candidates")


if __name__ == "__main__":
    main()
