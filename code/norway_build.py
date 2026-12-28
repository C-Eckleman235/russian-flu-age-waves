"""Check data/norway_printed.txt against its printed totals and write data/norway_monthly.csv (prereg 03, section 5)."""
import csv, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); G = ["0_4", "5_14", "15_29", "30_59", "60p", "unknown", "all"]
T, k = {}, None
for l in open(os.path.join(R, "data", "norway_printed.txt")):
    p = l.split()
    if len(p) == 2: k = (int(p[0]), p[1]); T[k] = []
    elif p: assert len(p) == 14, (k, l); T[k].append([int(v) for v in p])
assert len(T) == 27 and all(len(t) == 7 for t in T.values())
n = bad = 0
def check(what, a, b):
    global n, bad
    n += 1
    if a != b: bad += 1; print("FAIL", what, "sum", a, "printed", b)
for (y, p), t in T.items():
    for g, r in zip(G, t): check((y, p, g, "row"), sum(r[:13]), r[13])
    for c in range(14): check((y, p, "column", c + 1), sum(r[c] for r in t[:6]), t[6][c])
    if p == "country":
        for i, g in enumerate(G):
            for c in range(14): check((y, g, "towns + rural, column", c + 1), T[y, "towns"][i][c] + T[y, "rural"][i][c], t[i][c])
# volume 276, table 23: five-year sums, whole country
S = """4665 4229 4796 4213 4369 3958 4376 3910 3433 3670 3898 4577 3 50097
1446 1267 1321 1312 1349 1285 1294 1074 996 1110 1080 1159 1 14694
1509 1402 1568 1501 1502 1389 1411 1160 1132 1201 1235 1452 3 16465
2796 2579 2741 2722 2585 2354 2221 2085 2048 2145 2319 2593 6 29194
5528 4974 5761 5097 4988 4133 3895 3760 3645 4451 4862 5454 1 56549
5 0 9 12 5 2 5 3 5 1 6 10 20 83
15949 14451 16196 14857 14798 13121 13202 11992 11259 12578 13400 15245 34 167082"""
for i, r in enumerate(S.split("\n")):
    for c, v in enumerate(r.split()): check(("1886-90", G[i], "five-year volume, column", c + 1), sum(T[y, "country"][i][c] for y in range(1886, 1891)), int(v))
print(f"{n - bad} of {n} checks pass")
with open(os.path.join(R, "data", "norway_monthly.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow("year place group jan feb mar apr may jun jul aug sep oct nov dec unknown total".split())
    for (y, p), t in T.items():
        for g, r in zip(G, t): w.writerow([y, p, g, *r])
