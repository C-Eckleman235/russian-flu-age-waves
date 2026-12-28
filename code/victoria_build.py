"""Check data/victoria_printed.txt against its own printed totals and write data/victoria_monthly.csv."""
import os
import pandas as pd
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
G = ["all", "u1", "u5"] + [f"{a}_{a+5}" for a in range(5, 80, 5)] + ["80p", "ns"]; MON = "jan feb mar apr may jun jul aug sep oct nov dec".split()
B, cur = {}, None
for l in open(os.path.join(D, "victoria_printed.txt"), encoding="utf-8"):
    l = l.split("#")[0].split()
    if not l: continue
    if l[-1] in "LR": cur = B.setdefault((int(l[0]), l[1]), []); continue
    cur.append([0 if v == "-" else int(v) for v in l])
R, bad, n = [], [], 0
for y in sorted({k[0] for k in B}):
    L, r = B[y, "L"], B[y, "R"]
    for b, w in ((L, 13), (r, 14)): assert len(b) == len(G), (y, "rows", len(b)); [print("WIDTH", y, G[i], len(v)) for i, v in enumerate(b) if len(v) != w]
    M = {(g, s): L[i][3 + s:13:2] + r[i][s::2] for i, g in enumerate(G) for s in (0, 1)}
    for i, g in enumerate(G):
        for s in (0, 1):
            n += 1; e = sum(M[g, s]) - L[i][1 + s]
            if e: bad.append((y, "row", g, "MF"[s], e))
            R.append([y, "mf"[s], g, *M[g, s], L[i][1 + s]])
        n += 1; e = L[i][1] + L[i][2] - L[i][0]
        if e: bad.append((y, "persons", g, "", e))
    for s in (0, 1):
        for k in range(13):
            v = lambda g: M[g, s][k] if k < 12 else L[G.index(g)][1 + s]
            n += 1; e = sum(v(g) for g in G[2:]) - v("all")
            if e: bad.append((y, "column", MON[k] if k < 12 else "year", "MF"[s], e))
for b in bad: print("  off by", b[-1], b[:-1])
print(f"{len({k[0] for k in B})} years, {n - len(bad)} of {n} checks pass")
with open(os.path.join(D, "victoria_monthly.csv"), "w", encoding="utf-8", newline="\n") as f:
    f.write("# Deaths by month, sex and age, colony of Victoria. Source: Statistical Register of Victoria, 'Ages at Death: Summary by Months'. u1 = under 1, u5 = under 5 (includes u1), 80p = 80 and over, ns = age not specified\n")
    pd.DataFrame(R, columns=["year", "sex", "group", *MON, "year_printed"]).to_csv(f, index=False, lineterminator="\n")
