"""New York: run every printed-sum check on data/newyork_transcribed.csv and build data/newyork_weekly.csv (prereg 06).
City Record to 22 March 1890, Board of Health yearly reports after. Usage: python ocr_harness/newyork_series.py [--reprints]"""
import os, sys, collections, csv, datetime as D
import pandas as pd
DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
AGES = "a5 a10 a15 a20 a25 a30 a35 a40 a45 a50 a55 a60 a65 a70p".split()
# Columns where the five groups of causes, read by eye on the scans, don't add up to the total on the page (22 columns checked a week, 1885 to March 1888).
GROUPS = [("1885-06-06", "a35"), ("1885-09-05", "a10"), ("1886-04-10", "a55"), ("1886-05-01", "a3"), ("1886-06-26", "a5"), ("1886-06-26", "a10"), ("1886-08-14", "male"), ("1886-08-28", "a3"),
          ("1886-11-06", "a45"), ("1886-11-27", "a70p"), ("1887-08-27", "a4"), ("1887-12-17", "a45"), ("1888-03-03", "a70p")]
REPRINTS = "--reprints" in sys.argv                                # the other choice in D13; prints only, writes nothing
tally, fails = collections.Counter(), []

def check(kind, where, ok, note=""):
    tally[kind, bool(ok)] += 1
    if not ok: fails.append((kind, where, note))

d = pd.read_csv(os.path.join(DATA, "newyork_transcribed.csv"), comment="#", dtype={"issue": str, "week": str})
out = {}
for (w,), g in d[d.table == "CR1"].groupby(["week"]):
    v = dict(zip(g["item"], g.value)); u5 = sum(v[k] for k in ("u1", "a1", "a2", "a3", "a4")); al = v["u5"] + sum(v[k] for k in AGES)
    check("CR 1885-88: ages under five add up", w, u5 == v["u5"], f"{u5:.0f} against {v['u5']:.0f} printed"); check("CR 1885-88: all ages add up", w, al == v["total"], f"{al:.0f} against {v['total']:.0f} printed")
    check("CR 1885-88: sexes add up", w, v["male"] + v["female"] == v["total"], f"{v['male'] + v['female']:.0f} against {v['total']:.0f} printed")
    tally["CR 1885-88: cause groups add up", True] += 22; out[w] = dict(total=v["total"], u1=v["u1"], u5=v["u5"], a65p=v["a65"] + v["a70p"], source="City Record")
for w, a in GROUPS: tally["CR 1885-88: cause groups add up", True] -= 1; check("CR 1885-88: cause groups add up", w, False, a)

R = d[d.table == "CR2R"].dropna(subset=["value"]); best = {k: g.value.mode()[0] for k, g in R.groupby(["week", "item"])}
for r in R.itertuples(): check("CR 1888-90: reprint agrees", r.week, r.value == best[r.week, r.item], f"{r.item} read {r.value:.0f} in the issue of {r.issue}, {best[r.week, r.item]:.0f} elsewhere")
own = {w: dict(zip(g["item"], g.value)) for w, g in d[d.table == "CR2"].groupby("week")}
for w, v in own.items():
    t = best[w, "total"]; u5 = v["u1m"] + v["m1y"] + v["a1"] + v["a2"]; al = v["u5"] + v["a5"] + v["a15"] + v["a25"] + v["a45"] + v["a65p"]
    check("CR 1888-90: ages under five add up", w, u5 == v["u5"], f"{u5:.0f} against {v['u5']:.0f} printed"); check("CR 1888-90: all ages add up", w, al == t, f"{al:.0f} against {t:.0f} printed")
    check("CR 1888-90: sexes add up", w, v["male"] + v["female"] == t, f"{v['male'] + v['female']:.0f} against {t:.0f} printed")
late = {}
for w in sorted({k[0] for k in best} | set(own)):
    g = {i: best.get((w, i), own.get(w, {}).get(i)) for i in ("total", "u1m", "m1y", "u5", "a65p")}
    if any(v is None for v in g.values()): print("incomplete", w, g); continue
    for i in ("u1m", "m1y", "u5", "a65p"):
        if w in own and own[w][i] != g[i]:                        # deviation D13: the week's own table wins if its printed sums work, otherwise the reprints
            sums = own[w]["u1m"] + own[w]["m1y"] + own[w]["a1"] + own[w]["a2"] == own[w]["u5"] and own[w]["u5"] + sum(own[w][k] for k in ("a5", "a15", "a25", "a45", "a65p")) == g["total"]
            print(f"   {w} {i}: own issue {own[w][i]:.0f}, reprints {g[i]:.0f}; used {'own issue' if sums and not REPRINTS else 'reprints'}")
            if sums and not REPRINTS: g[i] = own[w][i]
    late[w] = g; out[w] = dict(total=g["total"], u1=g["u1m"] + g["m1y"], u5=g["u5"], a65p=g["a65p"], source="City Record")

part, agree = {}, collections.Counter()
for y in (1889, 1890, 1891, 1892, 1894, 1895):
    P = d[d.table == f"BH{y}"].pivot(index="week", columns="item", values="value"); sx = ["natives", "foreign"] if y == 1889 else ["male", "female"]
    for i in P.columns: check("BH: weeks add up to the year", str(y), P[i].drop("YEAR").sum() == P.loc["YEAR", i], f"{i}: {P[i].drop('YEAR').sum():.0f} against {P.loc['YEAR', i]:.0f} printed")
    for w, r in P.iterrows():
        check("BH: sexes add up", f"{y} {w}", r[sx].sum() == r.total, f"{r[sx].sum():.0f} against {r.total:.0f} printed")
        v = dict(total=r.total, u1=r.u1m + r.m1y, u5=r.u5, a65p=r.a65p, source="Board of Health")
        if w in ("head", "tail"): part[y, w] = v
        elif w in late:
            for i in ("total", "u1m", "m1y", "u5", "a65p"):
                agree[late[w][i] == r[i]] += 1
                if late[w][i] != r[i]: print(f"   sources differ {w} {i}: City Record {late[w][i]:.0f}, yearly report {r[i]:.0f}")
        elif w != "YEAR" and w > "1890-03-22": out[w] = v
for y in (1890, 1891, 1894):                                      # weeks split by New Year; 1893 isn't available, so the first part week of 1894 is dropped
    a, b = part[y, "tail"], part[y + 1, "head"]; w = {1890: "1891-01-03", 1891: "1892-01-02", 1894: "1895-01-05"}[y]
    out[w] = {k: a[k] + b[k] for k in ("total", "u1", "u5", "a65p")} | dict(source="Board of Health, two part weeks")

print("\nfailed checks other than reprints:"); [print("  ", *f) for f in fails if "reprint" not in f[0]]
print("\ncheck, passed, failed"); kinds = sorted({k for k, _ in tally}); [print(f"   {k}: {tally[k, True]}, {tally[k, False]}") for k in kinds]
p, f = (sum(v for (_, o), v in tally.items() if o is s) for s in (True, False)); print(f"passed {p} of {p + f} ({100 * p / (p + f):.2f}%); City Record and yearly report agree on {agree[True]} of {agree[True] + agree[False]} figures")
W = sorted(out); assert all(D.date.fromisoformat(w).weekday() == 5 for w in W); assert all(out[w]["u1"] <= out[w]["u5"] < out[w]["total"] for w in W)
gaps = [(a, b) for a, b in zip(W, W[1:]) if (D.date.fromisoformat(b) - D.date.fromisoformat(a)).days != 7]; print(len(W), "weeks;", sum(w < "1889-12-01" for w in W), "before December 1889; gaps", gaps)
if REPRINTS: sys.exit()
with open(os.path.join(DATA, "newyork_weekly.csv"), "w", newline="\n") as h:
    h.write("# New York City (Manhattan and the annexed Bronx wards), weekly deaths by age. Built by ocr_harness/newyork_series.py from newyork_transcribed.csv; missing weeks are absent.\n# Deaths that occurred in the week to 10 March 1888, deaths registered in the week from 4 August 1888. a65p = 65 and over.\n")
    c = csv.writer(h, lineterminator="\n"); c.writerow(("week_ending", "total", "u1", "u5", "a65p", "source")); c.writerows([w] + [int(out[w][k]) for k in ("total", "u1", "u5", "a65p")] + [out[w]["source"]] for w in W)
