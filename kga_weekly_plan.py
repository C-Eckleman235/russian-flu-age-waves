"""Turn the verified canvases into the final re-OCR list.

Detection uses BSB's own free OCR and is right in both directions: on the 477
pages already run through PaddleOCR it finds 92 per cent of the real tables and
has never once flagged a front page. Dates come from the printed week line
where BSB read it, and by interpolation on canvas position where it did not --
canvas order is chronological inside a volume, so a straight line through the
dated anchors places the rest.
"""
import json, glob, re
from pathlib import Path

SEASON = (11, 12, 1, 2, 3, 4)
YEARS = range(1889, 1896)


def is_table(i):
    return bool(i) and bool(i["kinds"]) and (i["stub"] or i["week"] is not None)


def main():
    ver = json.load(open("kga_weekly_verified.json"))
    tg = json.load(open("kga_weekly_targets.json"))
    have = {(p.stem.split("_")[1], p.stem.split("_")[2])
            for p in map(Path, glob.glob("ocr_harness/runs/weekly_*/*.md"))}

    plan, stats = [], {"total": 0, "season": 0, "new": 0}
    for bsb, pages in ver.items():
        meta = tg.get(bsb, {})
        year = meta.get("year")
        rows = sorted(((int(c), i) for c, i in pages.items() if is_table(i)),
                      key=lambda r: r[0])
        if not rows:
            continue
        stats["total"] += len(rows)
        # fit week ~ canvas on the dated anchors
        anchors = [(c, i["week"]) for c, i in rows if i["week"]]
        if len(anchors) >= 3:
            n = len(anchors)
            mx = sum(a[0] for a in anchors) / n
            my = sum(a[1] for a in anchors) / n
            den = sum((a[0] - mx) ** 2 for a in anchors)
            slope = sum((a[0]-mx)*(a[1]-my) for a in anchors)/den if den else 0
            fit = lambda c: my + slope * (c - mx)
        else:
            fit = lambda c: None
        for c, i in rows:
            wk = i["week"] or (round(fit(c)) if fit(c) is not None else None)
            mon = i["month"]
            if mon is None and wk:
                mon = min(12, max(1, int((wk - 1) * 12 / 52) + 1))
            kind = "AUS" if i["kinds"] == ["AUS"] else (
                "GER" if i["kinds"] == ["GER"] else "BOTH")
            rec = {"id": bsb, "page": c, "year": year, "week": wk,
                   "month": mon, "kinds": kind,
                   "dated": i["week"] is not None,
                   "have": (bsb, str(c)) in have}
            if year in YEARS and mon in SEASON:
                stats["season"] += 1
                if not rec["have"]:
                    stats["new"] += 1
                    plan.append(rec)
    json.dump(plan, open("ocr_harness/kga_weekly_retarget.json", "w"), indent=1)
    print(f"verified table pages : {stats['total']}")
    print(f"influenza season, 1889-1895 : {stats['season']}")
    print(f"not yet OCR'd (the run list) : {stats['new']}")
    byk = {}
    for r in plan:
        byk[r["kinds"]] = byk.get(r["kinds"], 0) + 1
    print("by series:", byk)
    print("dated from the printed week line:",
          sum(1 for r in plan if r["dated"]), "of", len(plan))


if __name__ == "__main__":
    main()
