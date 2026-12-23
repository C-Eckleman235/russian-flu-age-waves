"""The D2 extension: H2 (infants) in the foreign cities of the KGA weekly table. Rules: deviations D2 and D8.
Usage: python infant_extension.py [--only London] [--windows fixed] [--boot N]"""
import argparse, json, os, sys
from multiprocessing import Pool
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import confirmatory as C
C.ALL = ["0_1"]

def frame(city):
    d = pd.read_csv(os.path.join(HERE, "data", "foreign_weekly.csv"), parse_dates=["week_end"]); d = d[d.city == city].sort_values("step")
    s = d.set_index("step").reindex(range(d.step.min(), d.step.max() + 1))
    pop = s.population.rolling(9, center=True, min_periods=1).median().ffill().bfill()
    births = s.births.shift(1).rolling(52, min_periods=26).mean() * 52          # preceding 52 weeks
    if city == "Wien": births *= pop / pop.shift(1).rolling(52, min_periods=26).mean()     # suburbs annexed
    x = pd.DataFrame({"date": s.week_end - pd.Timedelta(days=3), "step": s.index, "all": s.deaths, "0_1": s.deaths_u1,
                      "pop_all": pop if city == "Wien" else 1.0, "pop_0_1": births, "days": 7})
    return x

def windows(x, how):
    a = x.dropna(subset=["all"]).reset_index(drop=True)
    if how == "rule": W = [(a.date[p] , a.date[q], m) for p, q, m in C.detect(a, False)[0]]
    else: W = [(pd.Timestamp(p), pd.Timestamp(q), pd.Timestamp(p) + (pd.Timestamp(q) - pd.Timestamp(p)) / 2) for p, q in C.FIXED.values()]
    u = x.dropna(subset=["all", "0_1", "pop_0_1"]).reset_index(drop=True); out = []
    for p, q, m in W:
        i = np.flatnonzero(((u.date >= p) & (u.date <= q)).values); n = round((q - p).days / 7) + (how == "rule")
        out.append((p, q, m, i, n))
    return u, out

def run(job):
    city, how, boot = job; x = frame(city); u, W = windows(x, how)
    # every detected wave leaves the baseline, read or not; only waves with 75% of their weeks are estimated
    st = u.date.values; keep = np.ones(len(u), bool)
    for p, q, *_ in W: keep &= ~((st >= np.datetime64(p - pd.Timedelta(days=14))) & (st <= np.datetime64(q + pd.Timedelta(days=14))))
    P = [w for w in W if w[2] >= pd.Timestamp("1889-10-01")]; E = [w for w in P if len(w[3]) >= .75 * w[4]]
    first = [w for w in P if w[2] < pd.Timestamp("1890-09-01")][:1]
    o = dict(city=city, weeks=len(u), baseline=int(keep.sum()), waves=[[str(w[0].date()), str(w[1].date()), len(w[3]), w[4]] for w in P])
    if not first or len(first[0][3]) < .75 * first[0][4] or len(E) < 2: return {**o, "why": "no first wave" if not first else "first wave unread" if len(first[0][3]) < .75 * first[0][4] else "no later wave"}
    X = C.design(u.date); y = u["0_1"].values; off = np.log(u.pop_0_1.values * 7.0); mu, al = C.fit(y, X, off, keep)
    rng = np.random.default_rng(18891894); bi = np.flatnonzero(keep); R = []; sim = np.empty((boot, len(E)))
    for k in range(boot):
        d = rng.choice(bi, len(bi)); r = C.sm.GLM(y[d], X[d], family=C.sm.families.NegativeBinomial(alpha=al), offset=off[d]).fit()
        for j, w in enumerate(E):
            m = np.exp(X[w[3]] @ r.params + off[w[3]]); sim[k, j] = y[w[3]].sum() - rng.negative_binomial(1 / al, 1 / (1 + al * m)).sum()
    f = [1e4 / u.pop_0_1.values[w[3]].mean() * w[4] / len(w[3]) for w in E]      # scaled up for unread weeks
    rate = [float((y - mu)[w[3]].sum() * g) for w, g in zip(E, f)]; q = lambda j: [float(v) for v in np.percentile(sim[:, j] * f[j], [2.5, 97.5])]
    j = 1 + int(np.argmax(rate[1:])); a, b = rate[0], rate[j]
    return {**o, "est": [dict(start=str(w[0].date()), end=str(w[1].date()), rate=rt, ci=q(i), pct=float(100 * (y - mu)[w[3]].sum() / mu[w[3]].sum())) for i, (w, rt) in enumerate(zip(E, rate))],
            "first": a, "first_ci": q(0), "later": b, "later_ci": q(j), "later_wave": str(E[j][0].date()), "low_first": bool(a < 20), "met": bool(a < 20 and b > 0 and b > 2 * max(a, 0))}

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--only"); ap.add_argument("--windows", default="rule"); ap.add_argument("--boot", type=int, default=1000); a = ap.parse_args()
    cities = [a.only] if a.only else sorted(set(pd.read_csv(os.path.join(HERE, "data", "foreign_weekly.csv")).city) - {"London"})
    with Pool(min(6, len(cities))) as pool: R = pool.map(run, [(c, a.windows, a.boot) for c in cities], chunksize=1)
    for r in R:
        if "why" in r: print(f"{r['city']:14} not analysable: {r['why']}; waves {[w[0] for w in r['waves']]}"); continue
        print(f"{r['city']:14} first {r['first']:+7.1f} ({r['first_ci'][0]:+.0f} to {r['first_ci'][1]:+.0f})  later {r['later']:+7.1f} ({r['later_ci'][0]:+.0f} to {r['later_ci'][1]:+.0f}) from {r['later_wave']}  {'MET' if r['met'] else 'not met'}")
        if a.only: print("  ", [(e["start"], e["end"], round(e["rate"], 1)) for e in r["est"]])
    if not a.only:
        T = [r for r in R if "met" in r]; n = len(T)
        for lab, U in (("all", T), ("without Copenhagen", [r for r in T if r["city"] != "Kopenhagen"])):
            print(f"{lab}: met {sum(r['met'] for r in U)} of {len(U)}; first wave over 20 in {sum(not r['low_first'] for r in U)}; interval wholly over 20 in {sum(r['first_ci'][0] > 20 for r in U)}, wholly under 20 in {sum(r['first_ci'][1] < 20 for r in U)}")
        json.dump(R, open(os.path.join(HERE, "data", f"results_infants_{a.windows}.json"), "w"), indent=1)
