"""KGA German weekly table -> one dated weekly series per city (all-age deaths, deaths under 1, births).
Same rules as foreign_series.py (deviation D8). Writes data/german_weekly.csv. Computes no excess and dates no waves."""
import collections, csv, datetime as dt, glob, json, os, re, statistics as st, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import foreign_series as F
W = F.W

def pages():
    seen = {}
    for d in F.DIRS:
        for f in glob.glob(os.path.join(HERE, "runs", d, "*.md")): seen.setdefault(os.path.basename(f), f)
    out = []
    for b, f in seen.items():
        t = json.load(open(f, encoding="utf-8")); t = t.get("markdown_texts", "") if isinstance(t, dict) else t
        rows = [r for r in W.parse_page(f) if r.series == "german"]
        if len(rows) < 8: continue
        y, v, p = map(int, re.match(r"(\d{4})_bsb(\d+)_(\d+)", b).groups()); out.append([v, p, b, caption_end(t, y), rows])
    return sorted(out, key=lambda z: (z[0], z[1]))

def caption_end(t, year):
    m = W.CAP_GER.search(t)
    if not m: return None
    zone = t[max(0, m.start() - 300): m.end() + 300]
    for x in re.finditer(r"(?:[bd]is|[—–-])\s*(\d{1,2})\W{0,3}([A-Za-zäſ]{3,10})\W{0,3}(1\d{3})?", zone):
        for y in (int(x[3]) if x[3] else year, year, year - 1):
            e = F.d8(y, F.mon(x[2]), int(x[1]))
            if e and e.weekday() == 5 and abs(e.year - year) <= 1: return e
    return None

def fill(P):
    """A table with an unreadable date takes the week missing between its neighbours, if exactly one is missing."""
    for i, p in enumerate(P):
        if p[3] is None and 0 < i < len(P) - 1 and P[i-1][3] and P[i+1][3] and (P[i+1][3] - P[i-1][3]).days == 14:
            p[3] = P[i-1][3] + dt.timedelta(7)
    return P

KEYED = {"Königsberg": "Königsberg i.Pr.", "Freiburg": "Freiburg i.B.", "Mülhausen": "Mülhausen i.E.", "Plauen": "Plauen i.V.", "Straßburg": "Straßburg i.E."}

def keyed():
    """Five weekly pages read by eye (keyed_weekly.py)."""
    P = collections.defaultdict(list)
    num = lambda s, f=int: f(s) if s not in ("", "None") else None
    for r in csv.DictReader(open(os.path.join(os.path.dirname(HERE), "data", "german_weekly_keyed.csv"), encoding="utf-8")):
        c = KEYED.get(r["city"]) or W.canon_city(r["city"])[0] or r["city"]
        P[r["source_page"], r["week_end"]].append(W.WeekRow(city=c, raw_city=r["city"], year=int(r["week_end"][:4]), series="german", population=num(r["population"]), births=num(r["births"]),
                                             deaths=num(r["deaths"]), deaths_u1=num(r["deaths_u1"]), rate=num(r["rate"], float)))
    return [[int(k[0][3:11]), int(k[0].split("_")[1]), k[0], dt.date.fromisoformat(k[1]), v] for k, v in P.items()]

if __name__ == "__main__":
    P = fill(pages()); have = {(p[0], p[1]) for p in P}; P = sorted(P + [k for k in keyed() if (k[0], k[1]) not in have], key=lambda z: (z[0], z[1]))
    F.pages = lambda: P; F.FIX = {}
    P, lost, T, stat = F.build(); print("tables", len(P), "undated", lost, dict(stat))
    weeks = {p[3] for p in P if p[3]}; full = {dt.date(1887, 1, 1) + dt.timedelta(7 * i) for i in range(471)}
    print("weeks with no table, by year", dict(sorted(collections.Counter(d.year for d in full - weeks).items())))
    # D11: a footnote mark run into the population ("9) 261 105" read as 9261105). Blank it; no other field is touched.
    fixed = 0
    for c, S in T.items():
        m = st.median([v[2].population for v in S.values() if v[2].population] or [0])
        for v in S.values():
            if v[2].population and not m / 3 <= v[2].population <= 3 * m: v[2].population = None; fixed += 1
    print("absurd populations blanked:", fixed)
    out = []; print(f"{'city':18}{'weeks':>6}{'blank':>6}{'checked%':>9}{'u1+births':>10}{'Nov89-Feb90':>12}  verdict")
    for c in sorted(T, key=lambda c: -len(T[c])):
        S = T[c]
        if len(S) < 100: print(f"{c:18}{len(S):6}  out: fewer than 100 weeks"); continue
        ok = [k for k in sorted(S) if S[k][1] == "ok"]; bad = sum(v[1] == "fail" for v in S.values())
        med = lambda k, f: st.median([v for j in range(k - 4, k + 5) if j != k and j in S and S[j][1] == "ok" and (v := getattr(S[j][2], f)) is not None] or [0])
        both = 0; rows = []
        for k in ok:
            e, _, r, b = S[k]; m, mb = med(k, "deaths_u1"), med(k, "births"); u = r.deaths_u1; br = r.births if isinstance(r.births, int) else None
            if u is not None and m >= 8 and (u > 3 * m or u * 3 < m): u = None
            if br is not None and mb and not mb / 3 <= br <= 3 * mb: br = None
            both += u is not None and br is not None; rows.append([c, e.isoformat(), k, r.population, br, r.deaths, u, b])
        pct = 100 * len(ok) / max(1, len(ok) + bad); fw = sum(dt.date(1889, 11, 1) <= S[k][0] <= dt.date(1890, 3, 1) for k in ok)
        why = (["checks"] if pct < 90 else []) + (["under-1 or births"] if both < 100 else [])
        print(f"{c:18}{len(S):6}{len(S)-len(ok)-bad:6}{pct:9.1f}{both:10}{fw:12}  {'IN' if not why else 'out: ' + ', '.join(why)}")
        if not why: out += rows
    with open(os.path.join(os.path.dirname(HERE), "data", "german_weekly.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow("city week_end step population births deaths deaths_u1 source_page".split()); w.writerows(out)
    print("rows written", len(out), "cities", len({r[0] for r in out}))
