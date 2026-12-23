#!/usr/bin/env python3
"""KGA monthly deaths by age -> one tidy series per city, on the six frozen bands.

City names are NOT taken from the OCR: they are set sideways in Fraktur and mostly
illegible to it. Every block was identified by eye on the page scan, and is keyed
here by its printed January live births, which the OCR reads reliably. Block ORDER
is not used, because the OCR reorders blocks on at least one page (1889, p. 388).

Age columns are assigned by the printed layout of each page (read off the scans) and
accepted only if the ages sum EXACTLY to the printed death total for that month.
Rows that fail go to monthly_failures.json; hand readings go in
monthly_corrections.json and must pass the same test.
"""
import collections, glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE]
import parse_paddle as P
from schema import MONTHS

BANDS = ["0_1", "1_5", "5_20", "20_40", "40_60", "60p"]
FULL = {"A": [2, 2, 2, 2, 1, 2],      # 5-15, 15-20, ... (1886-88, part of 1889)
        "B": [2, 2, 3, 2, 1, 2],      # 5-10, 10-15, 15-20, ... (from 1889)
        "C": [1, 1, 2, 2, 1, 2],      # as A, legitimacy not split
        "D": [1, 1, 3, 2, 1, 2],      # as B, legitimacy not split
        "S": [1, 1, 1, 1, 1, 1]}      # brackets printed joined: our bands already
# page -> {January live births: (city, layout)}
PAGES = {
 "bsb11465136_264": (1885, {2209: ("Wien", "X85"), 614: ("Stockholm", "X85")}),
 "bsb11465136_316": (1885, {939: ("Breslau", "C"), 707: ("Dresden", "C"), 505: ("Koenigsberg", "C")}),
 "bsb11465137_190": (1886, {786: ("Muenchen", "A"), 328: ("Nuernberg", "A"), 496: ("Leipzig", "A")}),
 "bsb11465137_346": (1886, {4177: ("Berlin", "A"), 971: ("Breslau", "A"), 1430: ("Hamburg", "A")}),
 "bsb11465138_112": (1886, {521: ("Bruessel", "C"), 547: ("Stockholm", "C")}),
 "bsb11465138_120": (1886, {650: ("Dresden", "A"), 330: ("Elberfeld", "A"), 2370: ("Wien", "A")}),
 "bsb11465139_262": (1887, {4265: ("Berlin", "A"), 790: ("Muenchen", "A"), 680: ("Dresden", "A")}),
 "bsb11465139_346": (1887, {864: ("Breslau", "A"), 340: ("Nuernberg", "A"), 1361: ("Hamburg", "A")}),
 "bsb11465140_40": (1887, {305: ("Aachen", "S"), 380: ("Elberfeld", "A"), 460: ("Leipzig", "A")}),
 "bsb11465140_54": (1887, {2419: ("Wien", "C"), 451: ("Bruessel", "C"), 646: ("Stockholm", "C")}),
 "bsb11465141_298": (1888, {4269: ("Berlin", "A"), 786: ("Muenchen", "A"), 1478: ("Hamburg", "A")}),
 "bsb11465141_334": (1888, {966: ("Breslau", "A"), 375: ("Nuernberg", "A"), 487: ("Leipzig", "A")}),
 "bsb11465142_194": (1888, {308: ("Aachen", "S"), 669: ("Dresden", "A"), 2352: ("Wien", "A")}),
 "bsb11465144_186": (1889, {4392: ("Berlin", "B"), 404: ("Nuernberg", "B"), 606: ("Leipzig", "B")}),
 "bsb11465144_330": (1889, {928: ("Breslau", "A"), 716: ("Dresden", "A"), 1491: ("Hamburg", "A")}),
 "bsb11465144_406": (1889, {339: ("Aachen", "S"), 382: ("Elberfeld", "A"), 866: ("Muenchen", "A")}),
 "bsb11465145_160": (1889, {934: ("Koeln", "A"), 2418: ("Wien", "A"), 601: ("Stockholm", "A")}),
 "bsb11465146_296": (1890, {4396: ("Berlin", "B"), 1012: ("Muenchen", "B"), 734: ("Dresden", "B"), 1660: ("Hamburg", "B")}),
 "bsb11465146_314": (1890, {987: ("Breslau", "B"), 416: ("Elberfeld", "B"), 381: ("Frankfurt", "B"), 943: ("Leipzig", "B")}),
 "bsb11465147_388": (1890, {2305: ("Wien", "D"), 620: ("Stockholm", "D"), "99": ("Warschau", "D")}),
 "bsb11465148_186": (1891, {4810: ("Berlin", "B"), 420: ("Elberfeld", "B"), 450: ("Nuernberg", "B"), 835: ("Dresden", "B")}),
 "bsb11465148_206": (1891, {1099: ("Breslau", "B"), 1184: ("Muenchen", "B"), 1333: ("Leipzig", "B"), 1805: ("Hamburg", "B")}),
 "bsb11465150_326": (1892, {4786: ("Berlin", "B"), 1105: ("Muenchen", "B"), 831: ("Dresden", "B"), 1744: ("Hamburg", "B")}),
 "bsb11465150_522": (1892, {1029: ("Breslau", "B"), 399: ("Elberfeld", "B"), 415: ("Nuernberg", "B"), 1308: ("Leipzig", "B")}),
 "bsb11465154_214": (1893, {4615: ("Berlin", "B"), 1131: ("Muenchen", "B"), 895: ("Dresden", "B"), 1784: ("Hamburg", "B")}),
 "bsb11465154_332": (1893, {1040: ("Breslau", "B"), 998: ("Koeln", "B"), 425: ("Nuernberg", "B"), 1271: ("Leipzig", "B")}),
 "bsb11465154_432": (1893, {323: ("Aachen", "S"), 397: ("Elberfeld", "B"), 419: ("Frankfurt", "B")}),
 "bsb11465156_222": (1894, {4270: ("Berlin", "B"), 1110: ("Muenchen", "B"), 1219: ("Leipzig", "B"), 1902: ("Hamburg", "B")}),
 "bsb11465156_338": (1894, {1100: ("Breslau", "B"), 474: ("Frankfurt", "B"), 989: ("Koeln", "B"), 416: ("Nuernberg", "B")}),
 "bsb11465157_64": (1894, {287: ("Aachen", "S"), 407: ("Elberfeld", "B"), 3885: ("Wien", "B")}),
 "bsb11787801_382": (1895, {4182: ("Berlin", "B"), 439: ("Nuernberg", "B"), 1289: ("Leipzig", "B"), 1834: ("Hamburg", "B")}),
 "bsb11787801_538": (1895, {1084: ("Breslau", "B"), 441: ("Elberfeld", "B"), 547: ("Frankfurt", "B"), 607: ("Chemnitz", "B")}),
}
# 1885 Vienna/Stockholm print 11-20 undivided: 6-10, 11-20, 21-30, 31-40, 41-60, 61-80, 81+
FULL["X85"] = [1, 1, 2, 2, 1, 2]

# How many printed columns make up each band, read off the scans, where the block
# departs from the page layout because neighbouring columns are bracketed together.
# "x" = the city printed no ages beyond infancy that year (the columns are dots).
GROUPS = {
    ("Nuernberg", 1886): "211212",
    ("Nuernberg", 1887): "211212",
    ("Nuernberg", 1888): "211212",
    ("Nuernberg", 1889): "212212",
    ("Nuernberg", 1891): "212212",
    ("Nuernberg", 1892): "212212",
    ("Nuernberg", 1893): "212212",
    ("Nuernberg", 1894): "212212",
    ("Nuernberg", 1895): "212212",
    ("Wien", 1885): "112212",
    ("Wien", 1886): "112212",
    ("Wien", 1887): "112212",
    ("Wien", 1888): "112212",
    ("Wien", 1889): "112212",
    ("Wien", 1890): "113212",
    ("Wien", 1894): "113212",
    ("Breslau", 1885): "112212",
    ("Breslau", 1887): "212212",
    ("Breslau", 1890): "222212",
    ("Breslau", 1891): "213212",
    ("Breslau", 1892): "213212",
    ("Breslau", 1893): "213212",
    ("Breslau", 1894): "213212",
    ("Breslau", 1895): "213212",
    ("Dresden", 1885): "112212",
    ("Dresden", 1890): "222212",
    ("Dresden", 1891): "222212",
    ("Dresden", 1892): "222212",
    ("Dresden", 1893): "222212",
    ("Muenchen", 1890): "222212",
    ("Muenchen", 1891): "222212",
    ("Muenchen", 1892): "222212",
    ("Muenchen", 1893): "222212",
    ("Elberfeld", 1889): "221212",
    ("Elberfeld", 1890): "221212",
    ("Elberfeld", 1891): "221212",
    ("Elberfeld", 1892): "221212",
    ("Elberfeld", 1893): "221212",
    ("Elberfeld", 1894): "221212",
    ("Elberfeld", 1895): "221212",
    ("Stockholm", 1885): "212112",
    ("Stockholm", 1886): "111112",
    ("Stockholm", 1887): "111112",
    ("Stockholm", 1889): "111112",
    ("Stockholm", 1890): "112112",
    ("Frankfurt", 1890): "113212",
    ("Koeln", 1893): "113212",
    ("Warschau", 1890): "112212",
    ("Koenigsberg", 1885): "112212",
    ("Bruessel", 1886): "x",
    ("Bruessel", 1887): "x",
    ("Leipzig", 1886): "x",
    ("Leipzig", 1887): "x",
    ("Leipzig", 1888): "x",
    ("Leipzig", 1889): "x",
    ("Leipzig", 1890): "x",
    ("Leipzig", 1891): "x",
    ("Leipzig", 1892): "x",
    ("Leipzig", 1893): "x",
    ("Leipzig", 1894): "x",
    ("Leipzig", 1895): "x",
    ("Hamburg", 1892): "x",
    ("Hamburg", 1893): "x",
    ("Hamburg", 1894): "x",
    ("Hamburg", 1895): "x",
    ("Chemnitz", 1895): "x",
}
# The 80+ column, keyed by eye from the scan where the OCR dropped it. Rows still
# have to sum exactly to the printed total, so a misreading cannot get through.
LAST = {
    ("Berlin", 1886): [54, 56, 68, 58, 54, 49, 56, 50, 41, 68, 45, 53],
    ("Breslau", 1886): [22, 10, 16, 17, 27, 12, 8, 16, 14, 13, 14, 11],
    ("Hamburg", 1886): [36, 31, 53, 38, 38, 22, 26, 18, 26, 25, 36, 38],
    ("Berlin", 1888): [75, 60, 77, 65, 52, 48, 51, 53, 50, 75, 66, 60],
    ("Muenchen", 1888): [39, 18, 17, 17, 26, 12, 11, 19, 16, 15, 22, 20],
    ("Hamburg", 1888): [46, 34, 39, 39, 30, 43, 21, 21, 31, 31, 29, 26],
    ("Frankfurt", 1895): [13, 16, 30, 17, 7, 10, 6, 3, 8, 10, 11, 5],
    ("Breslau", 1888): [22, 22, 25, 19, 27, 13, 21, 6, 15, 14, 9, 17],
    ("Elberfeld", 1887): [6, 6, 9, 4, 7, 3, 1, 3, 5, 6, 9, 6],
    ("Berlin", 1894): [104, 66, 67, 48, 54, 54, 46, 45, 47, 64, 52, 83],
    ("Muenchen", 1894): [33, 21, 27, 15, 19, 22, 22, 18, 23, 17, 19, 16],
    ("Frankfurt", 1894): [16, 8, 7, 10, 11, 10, 6, 7, 12, 12, 8, 11],
    ("Koeln", 1894): [27, 7, 19, 10, 13, 12, 11, 9, 14, 17, 12, 18],
}
UNKNOWN_COL = {"bsb11465136_316", "bsb11465142_194", "bsb11465145_160", "bsb11465147_388"}

# Printed year totals per age column, keyed from the scans. Where every column of a block
# adds up to these, the ages are right, and a leftover between a row's ages and its printed
# total is the source's own (deaths of unknown age, footnoted; or, for Breslau 1891, totals
# from the preliminary return beside ages from the final one). Three printed year totals are
# themselves misprints and are entered corrected, because the printed percentage and the grand
# total both agree with the monthly sum: Breslau 1887 761->766, Breslau 1888 769->759,
# Dresden 1889 1516->1560.
YEAR = {
    ('Breslau', 1887): "2406 766 1309 400 133 560 680 1388 1276 204",
    ('Wien', 1887): "5323 2589 878 650 1965 1929 3579 3220 408",
    ('Stockholm', 1887): "1307 849 316 670 717 709 145",
    ('Breslau', 1888): "2226 759 970 100 367 149 495 679 1367 1276 210",
    ('Elberfeld', 1887): "597 68 348 16 122 50 143 180 363 343 65",
    ('Dresden', 1887): "1429 311 587 51 190 106 367 457 915 960 149",
    ('Dresden', 1889): "1560 400 552 49 196 104 347 444 929 1055 152",
    ('Dresden', 1890): "1419 347 632 51 208 114 369 489 1026 1079 167",
    ('Breslau', 1890): "2495 768 1020 121 381 165 488 707 1435 1430 227",
    ('Nuernberg', 1891): "958 393 423 63 114 211 230 462 493 99",
    ('Dresden', 1891): "1302 346 477 35 174 94 348 449 968 1010 190",
    ('Breslau', 1891): "2640 846 1273 240 123 176 506 694 1531 1604 270",
    ('Muenchen', 1891): "2746 1337 874 210 333 151 505 582 1326 1504 283",
    ('Muenchen', 1892): "2783 1236 850 184 289 118 442 546 1336 1610 323",
    ('Dresden', 1892): "1730 425 603 39 216 103 370 428 1062 1221 202",
    ('Breslau', 1893): "2847 750 1340 253 106 202 512 709 1676 1631 256",
    ('Nuernberg', 1893): "1009 349 438 68 98 214 244 518 495 90",
    ('Breslau', 1894): "2447 770 1124 237 95 182 501 675 1529 1439 204",
    ('Nuernberg', 1894): "978 379 554 60 105 183 242 466 480 49",
    ('Breslau', 1895): "2889 858 1147 303 111 186 532 686 1609 1582 232",
    ('Nuernberg', 1895): "972 429 431 48 90 212 205 531 571 85",
    ('Wien', 1894): "10369 4704 823 374 885 2460 2652 5803 5148 756",
    ('Wien', 1885): "5755 2913 597 1114 2050 2027 3678 3397",
    ('Stockholm', 1885): "956 430 961 196 133 744 835 607",
}
# The outermost 81+ column is cut off at the page edge: it is the leftover, not an unknown.
CUT = {("Wien", 1885), ("Stockholm", 1885)}
FIX = {("Wien", 1885, 11, 0): 382, ("Nuernberg", 1891, 2, 9): 9,
       ("Muenchen", 1891, 5, 8): 110, ("Muenchen", 1892, 5, 8): 107, ("Muenchen", 1892, 4, 10): 39,
       ("Wien", 1894, 4, 3): 48}     # single cells, from the scan

# Pages the OCR never returned, keyed by eye (keyed_pages.py): same column check as above.
import keyed_pages as K
KEYED = {pg for pg in K.K}
for _pg, _bl in K.K.items():
    for _c, _b, _by, _r, _y in _bl: YEAR[_c, PAGES[_pg][0]] = _y.split(" ", 1)[1]

def group(city, year, layout):
    g = GROUPS.get((city, year))
    if g == "x": return None
    return [int(c) for c in g] if g else FULL[layout]

def clean(t):
    t = re.sub(r"\$?\^?\{?\s*\d{1,2}\)\s*\}?\$?", "", t).strip()
    t = t.replace(" ", "")
    if re.fullmatch(r"[.·…]*", t): return None            # blank or dots
    if re.fullmatch(r"[-—–_]+", t): return 0
    if re.fullmatch(r"\d{1,3}[.,]\d{1,2}", t): return float(t.replace(",", "."))
    return int(t) if re.fullmatch(r"\d+", t) else None

def raw_blocks(path):
    raw = open(path, encoding="utf-8").read()
    try: raw = json.loads(raw).get("markdown_texts", raw)
    except json.JSONDecodeError: pass
    g = P._TableGrab(); g.feed(raw); out = []
    for rows in g.tables:
        cur = None
        for r in rows:
            r = [(re.sub(r"\bO\w{1,3}ober", "Oktober", c[0]), *c[1:]) for c in r]
            i = next((i for i, c in enumerate(r[:3]) if P.which_month(c[0])), None)
            if i is None:
                j = next((i for i, c in enumerate(r[:3]) if re.match(r"\s*(Jahr|Zus)", c[0])), None)
                if j is not None and cur and "Jahr" not in cur: cur["Jahr"] = [c[0] for c in r[j + 1:]]
                continue
            m = P.which_month(r[i][0])
            if cur is None or m in cur: cur = {}; out.append(cur)
            cur[m] = [c[0] for c in r[i + 1:]]
    return out

def read_row(cells, pat, unknown, last=None):
    """-> set of (total, bands, unknown) whose ages sum exactly to the printed total."""
    v = [clean(c) for c in cells]; n = sum(pat); hits = set()
    while len(v) > 4 and v[-1] is None: v.pop()              # padding cells
    for k in range(4, min(10, len(v))):
        tot = v[k]
        if not isinstance(tot, int) or tot < 20: continue
        for skip in (1, 2):                                  # is a rate printed next?
            if skip == 2 and k + 1 < len(v) and isinstance(v[k + 1], int): continue
            for a, tail in ((v[k + skip:k + skip + n], v[k + skip + n:]),
                            (v[k + skip:k + skip + n - 1] + [last], [])):
                if len(a) != n or any(not isinstance(x, int) for x in a): continue
                unk = tail[0] if unknown and tail and isinstance(tail[0], int) else 0
                for u in {0, unk}:
                    if sum(a) + u == tot:
                        it = iter(a)
                        hits.add((tot, tuple(sum(next(it) for _ in range(q)) for q in pat), u))
    return hits

def by_columns(city, year, b, pat):
    """Read a block whose columns all reconcile with the printed year totals.
    -> {month: (total, ages, leftover)}, or None if any column does not."""
    want = [int(x) for x in YEAR[city, year].split()]; n = len(want); out = {}
    last = LAST.get((city, year))
    for i, m in enumerate(MONTHS, 1):
        c = CORR.get(f"{city}|{year}|{i}")
        v = [clean(x) for x in b.get(m, [])]
        while v and v[-1] is None: v.pop()
        k = next((k for k, x in enumerate(v) if isinstance(x, float)), 0) - 1
        if k < 4: k = next((k for k in range(5, len(v)) if all(isinstance(x, int) for x in v[k-2:k+1])
                            and v[k] == v[k-1] + v[k-2]), -1)
        if k < 4: k = 6 if len(v) > 6 else -1
        if any((city, year) == (x[0], PAGES[pg][0]) for pg in KEYED for x in K.K[pg]): k = 6   # fixed layout
        if k < 0 and not c: return m, "no total"
        if c and c.get("cells"): out[i] = (c["total"], c["cells"]); continue
        t = v[k] if isinstance(v[k], int) else v[k-1] + v[k-2] if isinstance(v[k-1], int) and isinstance(v[k-2], int) else None
        if t is None: return m, "total unreadable"
        a = [x for x in v[k + 1:] if not isinstance(x, float)]
        while len(a) > n and a[0] is None: a = a[1:]
        a = [x or 0 for x in a]
        if last and len(a) == n - 1: a.append(last[i - 1])
        if len(a) == n + 1:                                         # a joined cell read twice
            d = [j for j in range(n) if a[j] == a[j + 1]]
            if d: a.pop(min(d, key=lambda j: abs(t - sum(a) + a[j])))
        if len(a) != n: return m, len(a)
        for j in range(n): a[j] = FIX.get((city, year, i, j), a[j])
        out[i] = (t, a)
    got = [sum(r[1][j] for r in out.values()) for j in range(n)]
    if got != want: return "columns", [(j, g, w) for j, (g, w) in enumerate(zip(got, want)) if g != w]
    res = {}
    for i, (t, a) in out.items():
        left = t - sum(a)
        if (city, year) in CUT: a, left = a + [left], 0
        it = iter(a); res[i] = (t, [sum(next(it) for _ in range(q)) for q in pat], left)
    return res

def jan_births(b):
    v = [clean(c) for c in b.get("Januar", [])]
    return {x for x in v[:5] if isinstance(x, int)}

def load():
    idx = {}
    for d in ("modal", "monthly_rerun"):
        for f in glob.glob(os.path.join(HERE, "runs", d, "*.md")):
            idx["_".join(os.path.basename(f)[:-3].split("_")[-2:])] = f
    return idx

def build():
    ok, fail = [], []
    idx = load()
    cpath = os.path.join(HERE, "monthly_corrections.json")
    global CORR
    CORR = corr = json.load(open(cpath, encoding="utf-8")) if os.path.exists(cpath) else {}
    for page, (year, cities) in PAGES.items():
        bl = raw_blocks(idx[page]) if page in idx else []
        for key, (city, layout) in cities.items():
            b = next((b for b in bl if int(key) in jan_births(b)), None)
            pat = group(city, year, layout)
            if pat is None: continue
            col = by_columns(city, year, b, pat) if b and (city, year) in YEAR else None
            if isinstance(col, tuple): print("COLUMN CHECK", city, year, *col); col = None
            for m in MONTHS:
                if col:
                    t, bands, left = col[MONTHS.index(m) + 1]
                    ok.append(dict(city=city, year=year, month=MONTHS.index(m) + 1, page=page, total=t,
                                   bands=bands, unknown=left, how="hand" if page in KEYED else "columns")); continue
                rec = dict(city=city, year=year, month=MONTHS.index(m) + 1, page=page)
                c = corr.get(f"{city}|{year}|{rec['month']}")
                if c:
                    assert sum(c["bands"]) + c.get("unknown", 0) == c["total"], (city, year, m)
                    ok.append({**rec, "total": c["total"], "bands": c["bands"], "unknown": c.get("unknown", 0), "how": "hand"}); continue
                cells = (b or {}).get(m)
                if cells and (city, year) == ("Aachen", 1887):   # OCR printed the joined 5-20 cell twice
                    cells = [c for i, c in enumerate(cells) if i != 11]
                last = LAST.get((city, year))
                hits = read_row(cells, pat, page in UNKNOWN_COL, last[MONTHS.index(m)] if last else None) if cells else set()
                if len(hits) == 1:
                    t, bands, unk = next(iter(hits))
                    ok.append({**rec, "total": t, "bands": list(bands), "unknown": unk, "how": "ocr+80" if last else "ocr"})
                else:
                    fail.append({**rec, "cells": cells, "pat": pat,
                                 "why": "no page" if page not in idx else "no block" if b is None else
                                        "no row" if not cells else "sum" if not hits else "ambiguous"})
    return ok, fail

if __name__ == "__main__":
    ok, fail = build()
    json.dump(ok, open(os.path.join(HERE, 'monthly_ok.json'), 'w'))
    json.dump(fail, open(os.path.join(HERE, "monthly_failures.json"), "w"), indent=0)
    T = collections.defaultdict(lambda: [0, 0, collections.Counter()])
    for r in ok: T[r["city"], r["year"]][0] += 1
    for r in fail: T[r["city"], r["year"]][1] += 1; T[r["city"], r["year"]][2][r["why"]] += 1
    for k in sorted(T): print(*k, "ok", T[k][0], "fail", T[k][1], dict(T[k][2]))
    print("rows ok", len(ok), "fail", len(fail))
