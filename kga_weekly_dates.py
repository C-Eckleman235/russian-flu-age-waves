"""Attach a real date to every weekly-table page, so the overnight run can be
restricted to influenza season instead of guessing from position in the volume.

Each weekly table is headed e.g.
    "... 52. Woche vom 21. bis 27. Dezember 1890."
so the week number and month are printed on the page itself. This fetches the
per-page OCR text BSB already serves (no GPU, no re-OCR) and parses that line.
"""
import json, re, sys, time
from concurrent.futures import ThreadPoolExecutor
import requests

OCRURL = "https://api.digitale-sammlungen.de/ocr/{}/{}"
S = requests.Session()
S.headers["User-Agent"] = "research-script/1.0"

MONTHS = {"januar":1,"februar":2,"marz":3,"märz":3,"maerz":3,"april":4,"mai":5,
          "juni":6,"juli":7,"august":8,"september":9,"oktober":10,
          "november":11,"dezember":12}
SEASON = {11, 12, 1, 2, 3, 4}          # influenza season, Nov-Apr

WEEK = re.compile(r"(\d{1,2})\.\s*Woche\s+vom\s+(\d{1,2})\.?\s*(?:bis|und)?", re.I)
MONTH_RE = re.compile("|".join(MONTHS), re.I)
YEAR_RE = re.compile(r"\b(18[89]\d)\b")


def page_date(bsb, canvas):
    try:
        r = S.get(OCRURL.format(bsb, f"{canvas:08d}"), timeout=60)
        if r.status_code != 200:
            return None
        txt = re.sub(r"<[^>]+>", " ", r.text)
        txt = re.sub(r"\s+", " ", txt)[:4000]
        head = txt
        w = WEEK.search(head)
        months = [MONTHS[m.group(0).lower()] for m in MONTH_RE.finditer(head)]
        yrs = YEAR_RE.findall(head)
        return {"canvas": canvas,
                "week": int(w.group(1)) if w else None,
                "months": sorted(set(months))[:3],
                "year": int(yrs[0]) if yrs else None}
    except Exception:
        return None


def main():
    idx = json.load(open("kga_weekly_index.json", encoding="utf-8"))
    jobs = []
    for v in idx:
        for series in ("german_pages", "foreign_pages"):
            for c in v[series]:
                jobs.append((v["id"], v["vol"], v["year"], series.split("_")[0], c))
    print(f"{len(jobs)} weekly pages to date", flush=True)

    out, t0 = [], time.time()
    with ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(page_date, j[0], j[4]): j for j in jobs}
        for n, f in enumerate(futs, 1):
            pass
        for n, (f, j) in enumerate(futs.items(), 1):
            d = f.result()
            if d:
                d.update(id=j[0], vol=j[1], year=j[2], series=j[3])
                out.append(d)
            if n % 200 == 0:
                print(f"  {n}/{len(jobs)}  {time.time()-t0:.0f}s", flush=True)

    dated = [d for d in out if d["months"]]
    season = [d for d in dated if set(d["months"]) & SEASON]
    print(f"\n{len(out)} fetched, {len(dated)} with a readable month, "
          f"{len(season)} in Nov-Apr")
    undated = [d for d in out if not d["months"]]
    print(f"{len(undated)} undated -> included anyway, to avoid dropping real data")

    keep = season + undated
    keep = [k for k in keep if 1889 <= (k["year"] or k["vol_year"] if False else k["year"] or 0) <= 1895
            or k["year"] is None]
    json.dump(keep, open("kga_weekly_season.json", "w"), indent=1)
    print(f"wrote kga_weekly_season.json with {len(keep)} pages")
    by = {}
    for k in keep:
        by[k["series"]] = by.get(k["series"], 0) + 1
    print("by series:", by)


if __name__ == "__main__":
    main()
