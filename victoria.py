"""Prereg 05: H1 to H4 for Victoria, Australia. Usage: python victoria.py [--windows fixed|text] [--boot N] [--dates-only]"""
import argparse, calendar, json, os
import numpy as np, pandas as pd
import confirmatory as C
MON = "jan feb mar apr may jun jul aug sep oct nov dec".split()
FIVE = ["5_10", "10_15", "15_20", "20_25", "25_30", "30_35", "35_40", "40_45", "45_50", "50_55", "55_60", "60_65", "65_70", "70_75", "75_80", "80p"]
BAND = {"5_20": FIVE[:3], "20_40": FIVE[3:7], "40_60": FIVE[7:11], "60p": FIVE[11:]}
FIXED = [((1890, 3), (1890, 5)), ((1891, 9), (1891, 11))]
CENSUS = {1881: "1881-04-03", 1891: "1891-04-05", 1901: "1901-03-31"}

def population(dates, path=os.path.join(C.HERE, "data", "victoria_population.csv")):
    """Yearly mean population times the census share of each band, shares interpolated between censuses.
    Under 1 is not in the census table: births of the year are used, as an infant denominator."""
    p = pd.read_csv(path, comment="#"); at = dates.astype("datetime64[ns]").astype("int64"); tot = p[p.kind == "mean_population"]; b = p[p.kind == "births"]; mid = lambda ys: [pd.Timestamp(int(y), 7, 1).value for y in ys]
    P = {"all": np.interp(at, mid(tot.year), tot.value), "0_1": np.interp(at, mid(b.year), b.value)}; s = p[p.kind == "share"]
    for g, ages in {"u5": ["0_5"], **BAND}.items():
        v = [s[(s.year == y) & s.age.isin(ages)].value.sum() / 100 for y in CENSUS]; P[g] = P["all"] * np.interp(at, [pd.Timestamp(d).value for d in CENSUS.values()], v)
    P["1_5"] = P.pop("u5") - P["0_1"]; return P

def frame(d=None, pop=None):
    d = pd.read_csv(os.path.join(C.HERE, "data", "victoria_monthly.csv"), comment="#") if d is None else d; R = []
    for y, t in d.groupby("year"):
        t = t.groupby("group")[MON].sum()
        for m, k in enumerate(MON, 1):
            v = {b: float(t.loc[a, k].sum()) for b, a in BAND.items()}
            R.append(dict(date=pd.Timestamp(y, m, 15), days=calendar.monthrange(y, m)[1], step=y * 12 + m, **{"0_1": float(t.loc["u1", k]), "1_5": float(t.loc["u5", k] - t.loc["u1", k])}, **v, all=float(t.loc["all", k])))
    x = pd.DataFrame(R).sort_values("date").reset_index(drop=True)
    for g, v in (pop or population)(x.date).items(): x["pop_" + g] = v
    return x

def waves(x, windows):
    mid = lambda a, b: x.date[a] + (x.date[b] - x.date[a]) / 2
    if windows == "fixed": return [(a, b, mid(a, b)) for a, b in ((x.index[x.step == p[0] * 12 + p[1]][0], x.index[x.step == q[0] * 12 + q[1]][0]) for p, q in FIXED)]
    if windows == "text":     # D12: prereg 05 point 4.2 as worded, which the frozen code doesn't quite do
        return [(a, b, pd.Timestamp("1889-09-30") if pd.Timestamp("1889-10-01") <= m < pd.Timestamp("1890-03-01") else m) for a, b, m in C.detect(x, True, skip=())[0]
                if m.month not in (12, 1, 2) or pd.Timestamp("1889-10-01") <= m < pd.Timestamp("1890-03-01")]
    W = C.detect(x, True, skip=(12, 1, 2))[0]     # southern summer
    return [w if not pd.Timestamp("1889-10-01") <= w[2] < pd.Timestamp("1890-03-01") else (w[0], w[1], pd.Timestamp("1889-09-30")) for w in W]   # before influenza arrived: kept out of the baseline, not counted as a wave

def run(windows, boot, dates_only=False, x=None):
    x = frame() if x is None else x; W = waves(x, windows); f = lambda t: t.strftime("%Y-%m")
    print(f"\n=== Victoria {len(x)} months; runs:", ", ".join(f"{f(x.date[p])}..{f(x.date[q])}" for p, q, _ in W))
    if dates_only: return
    pan, res, nb = C.analyse("Victoria", x, True, W, boot, np.random.default_rng(18891894)); print("baseline months", nb)
    o = dict(place="Victoria", windows=windows, baseline=nb, waves=[[f(x.date[p]), f(x.date[q])] for p, q, _ in pan], excess={})
    for c in C.ALL:
        o["excess"][c] = [dict(obs=float(r["obs"]), exp=float(r["exp"]), excess=float(r["ex"]), pct=float(100 * r["ex"] / r["exp"]), rate=float(1e4 * r["ex"] / r["pop"]), ci=[float(v) for v in np.percentile(1e4 * r["sim"] / r["pop"], [2.5, 97.5])]) for r in res[c]]
        print(f"  {c:6}", "  ".join(f"{r['excess']:+6.0f} {r['pct']:+4.0f}% rate {r['rate']:+6.1f} ({r['ci'][0]:+.1f} to {r['ci'][1]:+.1f})" for r in o["excess"][c]))
    if len(pan) >= 2 and pan[0][2] < pd.Timestamp("1890-09-01"):
        o["tests"] = json.loads(json.dumps(C.verdicts(res), default=float))
        for h, v in o["tests"].items(): print("  ", h, {k: round(z, 2) if isinstance(z, float) else [round(t, 2) for t in z] if isinstance(z, list) else z for k, z in v.items()})
    else: print("   non-analysable: needs a first wave and a later one")
    print("  over-60s share of population at each wave:", [round(float(x.pop_60p[p:q + 1].mean() / x.pop_all[p:q + 1].mean()), 4) for p, q, _ in pan])
    return o

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--windows", default="rule"); ap.add_argument("--boot", type=int, default=1000); ap.add_argument("--dates-only", action="store_true"); a = ap.parse_args()
    o = run(a.windows, a.boot, a.dates_only)
    if o: json.dump(o, open(os.path.join(C.HERE, "data", f"results_victoria_{a.windows}.json"), "w", newline="\n"), indent=1)
