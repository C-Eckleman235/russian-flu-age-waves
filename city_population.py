"""Mid-year population and infants for each city-year, from the printed rates and births.
Writes data/city_population.csv."""
import calendar, collections, csv, os, statistics as st, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "ocr_harness"))
import monthly_series as M
ok, _ = M.build(); idx = M.load(); D = collections.defaultdict(dict)
for r in ok: D[r["city"], r["year"]][r["month"]] = r
rows = []
for page, (year, cities) in M.PAGES.items():
    bl = M.raw_blocks(idx[page]) if page in idx else []
    for key, (city, _) in cities.items():
        b = next((b for b in bl if int(key) in M.jan_births(b)), None)
        if not b or (city, year) not in D: continue
        est = {"days": [], "uniform": []}; births = []
        for i, m in enumerate(M.MONTHS, 1):
            v = [M.clean(c) for c in b.get(m, [])]
            t = next((v[j] for j in range(2, min(5, len(v))) if all(isinstance(x, int) for x in v[j-2:j+1]) and v[j] == v[j-1] + v[j-2]), None)
            if t is None: t = v[2] if len(v) > 2 and isinstance(v[2], int) and not isinstance(v[0], int) else None
            if t: births.append(t)
            rate = next((x for x in v[5:9] if isinstance(x, float)), None); d = D[city, year].get(i)
            if rate and d and 10 < rate < 80:
                n = calendar.monthrange(year, i)[1]
                est["days"].append(d["total"] * 365 * 1000 / n / rate); est["uniform"].append(d["total"] * 12000 / rate)
        def cv(e):          # median-based, so one misread rate cannot decide it
            m = st.median(e); return st.median(abs(x - m) for x in e) / m
        kind = min(est, key=lambda k: cv(est[k])) if len(est["days"]) >= 6 else None
        pop = round(st.median(est[kind])) if kind else None
        inf = sum(r["bands"][0] for r in D[city, year].values()) if len(D[city, year]) == 12 else None
        B = sum(births) * 12 / len(births) if len(births) >= 9 else None
        rows.append([city, year, pop, kind, round(100 * cv(est[kind]), 2) if kind else None, len(est["days"]), round(B) if B else None, len(births), inf, round(B - .67 * inf) if B and inf else None])
rows.sort()
with open(os.path.join(HERE, "data", "city_population.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow("city year population convention scatter_pct months_used births birth_months infant_deaths infants".split())
    w.writerows([r for r in rows if r[2] or r[9]])
for r in rows: print(*r)
