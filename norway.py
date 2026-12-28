"""Prereg 03: H1 and H3 for Norway. Usage: python norway.py [--windows fixed] [--place country|towns|rural] [--boot N] [--dates-only]"""
import argparse, calendar, json, os
import numpy as np, pandas as pd
import confirmatory as C
G = {"0_4": (0, 4), "5_14": (5, 14), "15_29": (15, 29), "30_59": (30, 59), "60p": (60, 999)}
C.BANDS = list(G); C.ALL = C.BANDS + ["all"]
MON = "jan feb mar apr may jun jul aug sep oct nov dec".split()

def exposures(path=os.path.join(C.HERE, "Downloaded Sources", "hmd", "NOR_Exposures_1x1.txt")):
    r = [l.split() for l in open(path, encoding="utf-8") if l[:1].isspace() or l[:1].isdigit()]
    e = {(int(a[0]), int(a[1].rstrip("+"))): float(a[4]) for a in r if len(a) == 5 and a[0].isdigit() and a[4] != "."}
    out = {}
    for y in range(1884, 1897):
        E = lambda a: e.get((y, a), 0.0)
        # born in (y-hi .. y-lo): whole ages lo..hi-1, plus half of age lo-1 and half of age hi
        out[y] = {g: sum(E(a) for a in range(lo, min(hi, 111))) + (E(hi) / 2 if hi < 999 else 0) + (E(lo - 1) / 2 if lo else 0) for g, (lo, hi) in G.items()}
        out[y]["all"] = sum(E(a) for a in range(111)); assert abs(sum(out[y][g] for g in G) - out[y]["all"]) < 1
    return out

def frame(place, d=None, exp=None):
    d = pd.read_csv(os.path.join(C.HERE, "data", "norway_monthly.csv"), comment="#") if d is None else d; exp = exp or exposures(); d = d[d.place == place]; R = []
    for y, t in d.groupby("year"):
        t = t.set_index("group")
        for m, k in enumerate(MON, 1):
            R.append(dict(date=pd.Timestamp(y, m, 15), days=calendar.monthrange(y, m)[1], step=y * 12 + m, **{g: float(t.loc[g, k]) for g in G}, all=float(t.loc["all", k])))
    x = pd.DataFrame(R).sort_values("date").reset_index(drop=True); mid = [pd.Timestamp(y, 7, 1).value for y in exp]
    for g in C.ALL: x["pop_" + g] = np.interp(x.date.astype("datetime64[ns]").astype("int64"), mid, [v[g] for v in exp.values()])
    return x

def run(place, windows, boot, dates_only=False, x=None):
    x = frame(place) if x is None else x; W = C.detect(x, True)[0] if windows == "rule" else C.fixed(x, True); f = lambda t: t.strftime("%Y-%m")
    print(f"\n=== {place} {len(x)} months; waves:", ", ".join(f"{f(x.date[p])}..{f(x.date[q])}" for p, q, _ in W))
    if dates_only: return
    pan, res, nb = C.analyse(place, x, True, W, boot, np.random.default_rng(18891894)); print("baseline months", nb)
    o = dict(place=place, windows=windows, baseline=nb, waves=[[f(x.date[p]), f(x.date[q])] for p, q, _ in pan], excess={})
    for c in C.ALL:
        o["excess"][c] = [dict(obs=float(r["obs"]), exp=float(r["exp"]), excess=float(r["ex"]), pct=float(100 * r["ex"] / r["exp"]), rate=float(1e4 * r["ex"] / r["pop"]),
                               ci=[float(v) for v in np.percentile(1e4 * r["sim"] / r["pop"], [2.5, 97.5])]) for r in res[c]]
        print(f"  {c:6}", "  ".join(f"{r['excess']:+6.0f} {r['pct']:+4.0f}% rate {r['rate']:+6.1f} ({r['ci'][0]:+.1f} to {r['ci'][1]:+.1f})" for r in o["excess"][c]))
    if len(pan) >= 2 and pan[0][2] < pd.Timestamp("1890-09-01"):
        res["0_1"], res["20_40"] = res["0_4"], res["15_29"]      # only so verdicts() runs; H2 and H4 are discarded
        V = json.loads(json.dumps(C.verdicts(res), default=float)); o["tests"] = {h: V[h] for h in (("H1", "H3") if place == "country" else ("H3",))}
        for h, v in o["tests"].items(): print("  ", h, {k: round(z, 2) if isinstance(z, float) else [round(t, 2) for t in z] if isinstance(z, list) else z for k, z in v.items()})
    else: print("   non-analysable: needs a first wave and a later one")
    return o

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--windows", default="rule"); ap.add_argument("--place", default="country"); ap.add_argument("--boot", type=int, default=1000); ap.add_argument("--dates-only", action="store_true"); a = ap.parse_args()
    o = run(a.place, a.windows, a.boot, a.dates_only)
    if o: json.dump(o, open(os.path.join(C.HERE, "data", f"results_norway_{a.place}_{a.windows}.json"), "w"), indent=1)
