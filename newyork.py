"""Prereg 06: H1 to H3 for New York City, weekly, with 65 and over in place of 60 and over.
Usage: python newyork.py [--windows fixed] [--registered-only] [--boot N] [--dates-only] [--simulate]"""
import argparse, json, os
import numpy as np, pandas as pd
import confirmatory as C
C.ALL = ["0_1", "1_5", "5_64", "60p", "all"]          # "60p" holds 65 and over here
REGISTERED = pd.Timestamp("1888-08-04")               # first week counted by registration

def population(dates):
    p = pd.read_csv(os.path.join(C.HERE, "data", "newyork_population.csv"), comment="#", parse_dates=["date"])
    day = lambda s: (s - pd.Timestamp("1890-01-01")).dt.days.values.astype(float); at = day(dates); t = p[p.kind == "total"]; x, y = day(t.date), np.log(t.value.values)
    i = np.clip(np.searchsorted(x, at) - 1, 0, len(x) - 2); P = {"all": np.exp(y[i] + (y[i + 1] - y[i]) * (at - x[i]) / (x[i + 1] - x[i]))}     # steady growth, carried on past 1895
    c = p[p.kind == "count"].pivot(index="date", columns="age", values="value"); xs = day(c.index.to_series())
    for g, a in (("0_1", "0_1"), ("1_5", "1_5"), ("60p", "65p")): P[g] = P["all"] * np.interp(at, xs, (c[a] / c.known).values)
    P["5_64"] = P["all"] - P["0_1"] - P["1_5"] - P["60p"]; return P

def frame(d=None):
    """One row a week: week_ending, total, u1, u5, a65p. Missing weeks are absent, never filled."""
    d = pd.read_csv(os.path.join(C.HERE, "data", "newyork_weekly.csv"), comment="#", parse_dates=["week_ending"]) if d is None else d
    d = d.sort_values("week_ending").reset_index(drop=True); assert (d.week_ending.dt.dayofweek == 5).all() and d.week_ending.is_unique
    x = pd.DataFrame({"date": d.week_ending - pd.Timedelta(days=3)}); x["days"] = 7; x["step"] = (d.week_ending - pd.Timestamp("1884-01-05")).dt.days // 7
    x["0_1"], x["1_5"], x["60p"], x["all"] = (v.astype(float) for v in (d.u1, d.u5 - d.u1, d.a65p, d.total)); x["5_64"] = x["all"] - x["0_1"] - x["1_5"] - x["60p"]
    for g, v in population(x.date).items(): x["pop_" + g] = v
    return x

def fixed(x):
    W = []
    for a, b in C.FIXED.values():
        a, b = pd.Timestamp(a), pd.Timestamp(b); i = np.flatnonzero((x.date >= a) & (x.date <= b)); need = len(pd.date_range(a, b, freq="W-WED"))
        if len(i) >= .75 * need: W.append((i[0], i[-1], a + (b - a) / 2))
        else: print(f"   window {a:%Y-%m-%d} to {b:%Y-%m-%d} dropped: {len(i)} of {need} weeks")
    return W

def run(x, windows="rule", boot=1000, dates_only=False, tag=""):
    W = C.detect(x, False)[0] if windows == "rule" else fixed(x); end = lambda i: (x.date[i] + pd.Timedelta(days=3)).strftime("%Y-%m-%d"); st = set(x.step)
    cut = lambda a, b: x.step[a] - 1 not in st or x.step[b] + 1 not in st or x.step[b] - x.step[a] != b - a
    before = int((x.date < pd.Timestamp("1889-12-01")).sum()); print(f"\n=== New York {tag} {len(x)} weeks, {before} before December 1889; runs:", ", ".join(f"{end(a)}..{end(b)}" + (" (cut short)" if cut(a, b) else "") for a, b, _ in W))
    if dates_only: return
    pan, res, nb = C.analyse("New York", x, False, W, boot, np.random.default_rng(18891894)); print("baseline weeks", nb)
    o = dict(place="New York", windows=windows, weeks=len(x), before=before, baseline=nb, waves=[[end(a), end(b), bool(cut(a, b))] for a, b, _ in pan], excess={})
    for c in C.ALL:
        n = "65p" if c == "60p" else c
        o["excess"][n] = [dict(obs=float(r["obs"]), exp=float(r["exp"]), excess=float(r["ex"]), pct=float(100 * r["ex"] / r["exp"]), rate=float(1e4 * r["ex"] / r["pop"]), ci=[float(v) for v in np.percentile(1e4 * r["sim"] / r["pop"], [2.5, 97.5])]) for r in res[c]]
        print(f"  {n:5}", "  ".join(f"{r['excess']:+6.0f} {r['pct']:+4.0f}% rate {r['rate']:+6.1f} ({r['ci'][0]:+.1f} to {r['ci'][1]:+.1f})" for r in o["excess"][n]))
    if len(pan) >= 2 and pan[0][2] < pd.Timestamp("1890-09-01"):
        o["tests"] = json.loads(json.dumps(C.verdicts({**res, "20_40": res["5_64"]}), default=float)); del o["tests"]["H4"]     # H4 can't be tested here
        for h, v in o["tests"].items(): print("  ", h, {k: round(z, 2) if isinstance(z, float) else [round(t, 2) for t in z] if isinstance(z, list) else z for k, z in v.items()})
    else: print("   non-analysable: needs a first wave and a later one")
    o["share_65p"] = [float(x.pop_60p[a:b + 1].mean() / x.pop_all[a:b + 1].mean()) for a, b, _ in pan]; print("  65+ share of population at each wave:", [round(v, 4) for v in o["share_65p"]]); return o

def simulate(seed, old, baby):
    """Made-up weeks with the real record's gaps. old/baby: added deaths per week at 65+ and under 1 in the first wave and in the later one."""
    rng = np.random.default_rng(seed); w = pd.DatetimeIndex([]).append([pd.date_range(a, b, freq="W-SAT") for a, b in (("1885-03-21", "1885-09-12"), ("1886-03-20", "1886-12-11"), ("1887-06-11", "1887-09-10"),
        ("1887-12-17", "1888-03-10"), ("1888-08-04", "1892-12-31"), ("1894-01-13", "1895-12-28"))])
    t = pd.Series(w); P = population(t); s = np.cos(2 * np.pi * (t.dt.dayofyear.values - 30) / 365); m = lambda g, r, k: P[g] * r / 52 * (1 + k * s)
    w1 = ((t >= "1889-12-28") & (t <= "1890-02-08")).values; w2 = ((t >= "1892-01-02") & (t <= "1892-02-13")).values; nb = lambda mu: rng.negative_binomial(200, 200 / (200 + mu)); add = lambda e: e[0] * w1 + e[1] * w2
    u1 = nb(m("0_1", .27, -.25) + add(baby)); o = nb(m("60p", .09, .2) + add(old)); c = nb(m("1_5", .05, .1) + add((20, 20))); r = nb(m("5_64", .013, .1) + add((250, 120)))
    return pd.DataFrame(dict(week_ending=w, u1=u1, u5=u1 + c, a65p=o, total=u1 + c + o + r))

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--windows", default="rule"); ap.add_argument("--registered-only", action="store_true"); ap.add_argument("--boot", type=int, default=1000)
    ap.add_argument("--dates-only", action="store_true"); ap.add_argument("--simulate", action="store_true"); a = ap.parse_args()
    if a.simulate:
        for name, old, baby in (("old hit harder later, babies spared first", (40, 120), (0, 60)), ("no change", (80, 80), (40, 40))):
            o = run(frame(simulate(1, old, baby)), a.windows, a.boot, tag="(made up: " + name + ")")
            if "tests" in o: print("   planted 65+", [7 * v for v in old], "under 1", [7 * v for v in baby], "->", {h: v["met"] for h, v in o["tests"].items()})
    else:
        x = frame(); x = x[x.date + pd.Timedelta(days=3) >= REGISTERED].reset_index(drop=True) if a.registered_only else x
        o = run(x, a.windows, a.boot, a.dates_only)
        if o: json.dump(o, open(os.path.join(C.HERE, "data", f"results_newyork_{a.windows}{'_registered' if a.registered_only else ''}.json"), "w", newline="\n"), indent=1)
