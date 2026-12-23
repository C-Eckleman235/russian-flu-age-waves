"""UNPLANNED, written after the infant results were seen. In the first wave, how did infants fare next to everyone aged 1+?
Percent excess over expected, same baseline model; first wave = first detected wave with midpoint from 1 Dec 1889."""
import json, os, sys
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import confirmatory as C, infant_extension as I
out = []
for c in sorted(set(pd.read_csv(os.path.join(HERE, "data", "foreign_weekly.csv")).city)):
    x = I.frame(c); u, W = I.windows(x, "rule"); u = u.reset_index(drop=True); keep = np.ones(len(u), bool)
    for p, q, *_ in W: keep &= ~((u.date >= p - pd.Timedelta(days=14)) & (u.date <= q + pd.Timedelta(days=14))).values
    P = [w for w in W if w[2] >= pd.Timestamp("1889-12-01") and len(w[3]) >= .75 * w[4]]
    if not P or P[0][2] > pd.Timestamp("1890-09-01"): continue
    X = C.design(u.date); L = np.log(7.0); z = np.zeros(len(u)) + L
    inf = u["0_1"].values; rest = (u["all"] - u["0_1"]).values; r = {}
    for k, y, off in (("inf", inf, np.log(u.pop_0_1.values * 7)), ("rest", rest, np.log(u.pop_all.values * 7.0))):
        mu, _ = C.fit(y, X, off, keep); r[k] = [100 * (y - mu)[w[3]].sum() / mu[w[3]].sum() for w in P]
        r[k + "_rate"] = [1e4 * (y - mu)[w[3]].sum() / u.pop_0_1.values[w[3]].mean() * w[4] / len(w[3]) for w in P] if k == "inf" else None
    out.append(dict(city=c, start=str(P[0][0].date()), end=str(P[0][1].date()), infants_pct=r["inf"][0], rest_pct=r["rest"][0], infant_rate=r["inf_rate"][0],
                    later=[[str(w[0].date()), a, b] for w, a, b in zip(P[1:], r["inf"][1:], r["rest"][1:])]))
    o = out[-1]; print(f"{c:14}{o['start']}  infants {o['infants_pct']:+5.0f}%  aged 1+ {o['rest_pct']:+5.0f}%  infant rate {o['infant_rate']:+6.1f}")
d = [o for o in out if o["city"] != "London"]; print(len(d), "cities; aged 1+ rose more in", sum(o["rest_pct"] > o["infants_pct"] for o in d), "; medians", round(np.median([o["infants_pct"] for o in d])), round(np.median([o["rest_pct"] for o in d])))
l = [(a, b) for o in d for _, a, b in o["later"]]; print(len(l), "later waves; aged 1+ rose more in", sum(b > a for a, b in l), "; medians", round(np.median([a for a, b in l])), round(np.median([b for a, b in l])))
json.dump(out, open(os.path.join(HERE, "data", "exploratory_infants_vs_rest.json"), "w"), indent=1)
