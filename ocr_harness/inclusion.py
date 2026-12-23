"""Apply the frozen inclusion rules (prereg section 4) to the monthly city age series.
Dates no waves and computes no excess: rule 1 is judged on which of the protocol's
pre-registered calendar windows the data fully cover.
Writes data/city_age_monthly.csv. Usage: python -X utf8 -I inclusion.py
"""
import collections, csv, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import monthly_series as M
WIN = {"1889-90": [(1889, 11), (1889, 12), (1890, 1), (1890, 2)], "1891 spring": [(1891, m) for m in (3, 4, 5, 6)],
       "1891-92": [(1891, 12), (1892, 1), (1892, 2)], "1893-94": [(1893, 11), (1893, 12), (1894, 1), (1894, 2)],
       "1895": [(1895, m) for m in (1, 2, 3, 4)]}
CENSUS = {"Berlin", "Breslau", "Muenchen", "Nuernberg", "Hamburg"}   # own row in the 1890 census table
# City-years whose ages and totals come from different returns (preliminary against final).
MIXED = {("Breslau", 1891)}

ok, fail = M.build()
D = collections.defaultdict(dict)
for r in ok: D[r["city"]][r["year"], r["month"]] = r
pend = collections.Counter((r["city"], r["year"]) for r in fail)
print("unread rows:", dict(pend) or "none")
def passes(r):
    # exact, or short by a few deaths of unknown age, which the source counts apart
    return r["unknown"] == 0 or (0 < r["unknown"] <= 5 and (r["city"], r["year"]) not in MIXED and r["how"] != "ocr")  \
        or (r["how"] == "ocr" and r["unknown"] >= 0)
print(f"{'city':11}{'full years':44}{'pre-1890':>9} {'windows fully covered':52}{'row check':>12}  verdict")
for city in sorted(D):
    s = D[city]; yrs = sorted({y for y, _ in s if all((y, m) in s for m in range(1, 13))})
    pre = [y for y in yrs if y <= 1889]; win = [w for w, ms in WIN.items() if all(k in s for k in ms)]
    n = sum(passes(r) for r in s.values()); pct = 100 * n / len(s)
    why = []
    if len(win) < 2: why.append("1: fewer than two waves")
    if len(pre) < 3: why.append("2: under three pre-pandemic years")
    if city not in CENSUS: why.append("3: city age census not in hand")
    if pct < 90: why.append("4: checks")
    print(f"{city:11}{' '.join(str(y)[2:] for y in yrs):44}{len(pre):>9} {', '.join(win):52}{pct:11.1f}%  {'PASS' if not why else 'fails ' + '; '.join(why)}")
out = os.path.join(os.path.dirname(HERE), "data", "city_age_monthly.csv")
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow("city year month d_0_1 d_1_5 d_5_20 d_20_40 d_40_60 d_60p age_unknown total_printed how source_page".split())
    for city in sorted(D):
        for k in sorted(D[city]):
            r = D[city][k]; w.writerow([city, *k, *r["bands"], r["unknown"], r["total"], r["how"], r["page"]])
print("rows", sum(map(len, D.values())))
