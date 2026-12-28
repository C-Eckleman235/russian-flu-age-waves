"""Prereg 02: in the first wave, did infant deaths rise less than deaths at age 1 and over? German cities, KGA weekly table.
Usage: python infant_gap.py [--windows fixed] [--only CITY ...] [--source foreign]   (--only never writes results)"""
import argparse, json, os, sys
from multiprocessing import Pool
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import confirmatory as C, infant_extension as I
SEEN = ["Berlin", "München", "Hamburg", "Breslau", "Dresden", "Nürnberg"]      # infant excess already computed from the monthly tables

def frame(city, source):
    d = pd.read_csv(os.path.join(HERE, "data", f"{source}_weekly.csv"), parse_dates=["week_end"]); d = d[d.city == city].sort_values("step")
    s = d.set_index("step").reindex(range(d.step.min(), d.step.max() + 1))
    pop = s.population.rolling(9, center=True, min_periods=1).median().ffill().bfill()
    births = s.births.shift(1).rolling(52, min_periods=26).mean() * 52
    if ((pop / pop.shift(9) - 1).abs() > .05).any(): births *= pop / pop.shift(1).rolling(52, min_periods=26).mean()   # suburbs annexed
    return pd.DataFrame({"date": s.week_end - pd.Timedelta(days=3), "step": s.index, "all": s.deaths, "0_1": s.deaths_u1, "pop_all": pop, "pop_0_1": births, "days": 7})

def run(job):
    city, how, source = job; x = frame(city, source); u, W = I.windows(x, how); u = u.reset_index(drop=True); keep = np.ones(len(u), bool)
    for p, q, *_ in W: keep &= ~((u.date >= p - pd.Timedelta(days=14)) & (u.date <= q + pd.Timedelta(days=14))).values
    good = [w for w in W if len(w[3]) >= .75 * w[4]]; T = pd.Timestamp
    first = [w for w in W if T("1889-12-01") <= w[2] < T("1890-09-01")][:1]
    o = dict(city=city, weeks=len(u), baseline=int(keep.sum()), pre=int((u.date < T("1889-10-01")).sum()))
    if o["pre"] < 75: return {**o, "why": "under 75 weeks before October 1889"}
    if not first: return {**o, "why": "no first wave"}
    if len(first[0][3]) < .75 * first[0][4]: return {**o, "why": "first wave under 75% readable"}
    E = first + [w for w in good if w[2] > first[0][2]]; X = C.design(u.date); inf = u["0_1"].values; rest = (u["all"] - u["0_1"]).values
    mi, _ = C.fit(inf, X, np.log(u.pop_0_1.values * 7.0), keep); mr, _ = C.fit(rest, X, np.log(u.pop_all.values * 7.0), keep)
    est = []
    for p, q, m, i, n in E:
        a, b = 100 * (inf[i].sum() / mi[i].sum() - 1), 100 * (rest[i].sum() / mr[i].sum() - 1)
        est.append(dict(start=str(p.date()), end=str(q.date()), infants=float(a), older=float(b), gap=float(b - a), exp_infants=float(mi[i].sum())))
    if est[0]["exp_infants"] < 20: return {**o, "why": "under 20 expected infant deaths in the first wave", "est": est}
    o.update(est=est, L1=bool(est[0]["gap"] > 0)); later = [e["gap"] for e in est[1:]]
    if later: o.update(later_gap=float(np.median(later)), L2=bool(est[0]["gap"] > np.median(later)))
    return o

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--windows", default="rule"); ap.add_argument("--only", nargs="*"); ap.add_argument("--source", default="german"); a = ap.parse_args()
    cities = a.only or sorted(set(pd.read_csv(os.path.join(HERE, "data", f"{a.source}_weekly.csv")).city) - set(SEEN))
    with Pool(min(6, len(cities))) as pool: R = pool.map(run, [(c, a.windows, a.source) for c in cities], chunksize=1)
    for r in R:
        if "why" in r: print(f"{r['city']:18} not counted: {r['why']}"); continue
        e = r["est"][0]; print(f"{r['city']:18} {e['start']}..{e['end']}  infants {e['infants']:+5.0f}%  older {e['older']:+5.0f}%  gap {e['gap']:+5.0f}  later gap {r.get('later_gap', float('nan')):+5.0f} ({len(r['est'])-1})")
    T = [r for r in R if "L1" in r]; rng = np.random.default_rng(18891894)
    for h in ("L1", "L2"):
        U = [r for r in T if h in r]; g = np.array([r["est"][0]["gap"] - (r["later_gap"] if h == "L2" else 0) for r in U]); k = sum(r[h] for r in U)
        ci = np.percentile(np.median(rng.choice(g, (10000, len(g))), axis=1), [2.5, 97.5])
        print(f"{h}: {k} of {len(U)} ({100*k/len(U):.0f}%); median {np.median(g):+.1f} points, resampling cities {ci[0]:+.1f} to {ci[1]:+.1f}")
    print("medians, first wave: infants", round(np.median([r["est"][0]["infants"] for r in T]), 1), "older", round(np.median([r["est"][0]["older"] for r in T]), 1))
    if not a.only and a.source == "german": json.dump(R, open(os.path.join(HERE, "data", f"results_gap_{a.windows}.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
