"""The pre-registered tests (prereg/01, with deviations D3-D6).
Usage: python confirmatory.py [--windows fixed] [--boot N] [--dk-infants age0]
"""
import argparse, calendar, collections, json, os, sys, warnings
import numpy as np, pandas as pd, statsmodels.api as sm
from scipy import stats
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "ocr_harness")]
BANDS = ["0_1", "1_5", "5_20", "20_40", "40_60", "60p"]; ALL = BANDS + ["all"]
COUNTED = ["Berlin", "Muenchen", "Hamburg", "Breslau", "Denmark"]; SEPARATE = ["Dresden", "Nuernberg"]
FIXED = {"1889-90": ("1889-11-15", "1890-02-28"), "1891 spring": ("1891-03-15", "1891-06-15"),
         "1891-92": ("1891-12-01", "1892-02-29"), "1893-94": ("1893-11-15", "1894-02-28"),
         "1895": ("1895-01-15", "1895-04-15")}

# ---------- data ----------
def city_frame(city):
    d = pd.read_csv(os.path.join(HERE, "data", "city_age_monthly.csv")); d = d[d.city == city]
    x = pd.DataFrame({"date": pd.to_datetime(dict(year=d.year, month=d.month, day=15)).values})
    for b in BANDS: x[b] = d["d_" + b].values.astype(float)
    x["all"] = np.where((city == "Breslau") & (d.year == 1891), d[["d_" + b for b in BANDS]].sum(axis=1), d.total_printed).astype(float)
    x["days"] = [calendar.monthrange(t.year, t.month)[1] for t in x.date]
    p = pd.read_csv(os.path.join(HERE, "data", "city_population.csv")); p = p[p.city == city]
    mid = lambda ys: [pd.Timestamp(int(y), 7, 1).value for y in ys]; at = x.date.astype("datetime64[ns]").astype("int64")
    r = p.dropna(subset=["population"]); tot = np.interp(at, mid(r.year), r.population); q = p.dropna(subset=["infants"])
    s = pd.read_csv(os.path.join(HERE, "data", "city_age_1890.csv"), comment="#").set_index("city")
    c = s.loc["dresden_leipzig_chemnitz" if city == "Dresden" else city]
    sh = lambda b: (c["m_" + b] + c["f_" + b]) / c.total
    P = {"all": tot, "1_5": tot, "5_20": tot, "0_1": np.interp(at, mid(q.year), q.infants),
         "20_40": tot * sh("15_40") * 0.814, "40_60": tot * sh("40_60"), "60p": tot * sh("60p")}
    for k, v in P.items(): x["pop_" + k] = v
    x["step"] = [t.year * 12 + t.month for t in x.date]
    return x.sort_values("date").reset_index(drop=True)

def denmark_frame(infants="combined"):
    d = pd.read_csv(os.path.join(HERE, "Downloaded Sources/pandemix/derived/denmark_weekly.csv"), parse_dates=["week"])
    x = pd.DataFrame({"date": d.week + pd.Timedelta(days=3)})
    for b in BANDS: x[b] = d[b].astype(float)
    if infants == "combined": x["0_1"] += d.no_age
    x["all"] = d.total.astype(float); x["days"] = 7
    h = pd.read_csv(os.path.join(HERE, "Downloaded Sources/hmd/exposures_bands_1884_1896.csv")); h = h[h.country == "DNK"].copy()
    h["all"] = h[BANDS].sum(axis=1); m = [pd.Timestamp(int(y), 7, 1).value for y in h.year]
    for b in ALL: x["pop_" + b] = np.interp(x.date.astype("datetime64[ns]").astype("int64"), m, h[b])
    x["step"] = np.arange(len(x)); return x

# ---------- model ----------
def design(dates):
    w = 2 * np.pi * dates.dt.dayofyear.values / 365
    return np.column_stack([np.ones(len(dates)), (dates - pd.Timestamp("1890-01-01")).dt.days.values / 365.25,
                            np.sin(w), np.cos(w), np.sin(2 * w), np.cos(2 * w)])

def fit(y, X, off, keep, alpha=None):
    if alpha is None:
        r = sm.GLM(y[keep], X[keep], family=sm.families.Poisson(), offset=off[keep]).fit(); mu = r.fittedvalues
        for _ in range(2):          # moment estimate from the Pearson dispersion, refit once
            f = lambda a: ((y[keep] - mu) ** 2 / (mu + a * mu ** 2)).sum() - (keep.sum() - X.shape[1])
            alpha = 1e-8 if f(1e-8) <= 0 else __import__("scipy.optimize", fromlist=["x"]).brentq(f, 1e-8, 10)
            r = sm.GLM(y[keep], X[keep], family=sm.families.NegativeBinomial(alpha=alpha), offset=off[keep]).fit(); mu = r.fittedvalues
    else:
        r = sm.GLM(y[keep], X[keep], family=sm.families.NegativeBinomial(alpha=alpha), offset=off[keep]).fit(start_params=None)
    return np.exp(X @ r.params + off), alpha

def detect(x, monthly, skip=(6, 7, 8, 9)):
    """Section 7. Gaps in the record break a run."""
    X, y, off = design(x.date), x["all"].values, np.log(x.pop_all.values * x.days.values)
    marked = np.zeros(len(x), bool)
    for _ in range(5):
        mu, a = fit(y, X, off, ~marked); hi = stats.nbinom.ppf(.95, 1 / a, 1 / (1 + a * mu)); new = y > hi
        if (new == marked).all(): break
        marked = new
    runs = []; st = x.step.values
    for i in np.flatnonzero(marked):
        if runs and st[i] == st[runs[-1][-1]] + 1: runs[-1].append(i)
        else: runs.append([i])
    need, gap = (2, 1) if monthly else (3, 3); merged = []
    for r in runs:                  # merge if the quiet stretch between is shorter than `gap`
        if merged and st[r[0]] - st[merged[-1][-1]] - 1 < gap: merged[-1] += r
        else: merged.append(r)
    W = []
    for r in merged:
        a, b = r[0], r[-1]
        if st[b] - st[a] + 1 < need: continue
        mid = x.date[a] + (x.date[b] - x.date[a]) / 2
        if mid.month in skip: continue
        W.append((a, b, mid))
    return W, mu, hi

def fixed(x, monthly):
    W = []
    for a, b in FIXED.values():
        a, b = pd.Timestamp(a), pd.Timestamp(b)
        if monthly:
            m0 = x.date - pd.to_timedelta(x.date.dt.day - 1, unit="D"); m1 = m0 + pd.to_timedelta(x.days - 1, unit="D")
            inn = ((np.minimum(m1, b) - np.maximum(m0, a)).dt.days + 1 >= 15).values
        else: inn = ((x.date >= a) & (x.date <= b)).values
        i = np.flatnonzero(inn)
        if len(i) and len(i) == x.step[i[-1]] - x.step[i[0]] + 1 and len(i) >= (3 if monthly else 8): W.append((i[0], i[-1], a + (b - a) / 2))
    return W

def analyse(name, x, monthly, W, boot, rng):
    st = x.step.values; keep = np.ones(len(x), bool)
    for a, b, _ in W: keep &= ~((st >= st[a] - 2) & (st <= st[b] + 2))
    pan = [w for w in W if w[2] >= pd.Timestamp("1889-10-01")]; X = design(x.date); bi = np.flatnonzero(keep)
    draws = [rng.choice(bi, len(bi)) for _ in range(boot)]; res = {}
    for c in ALL:
        y, off = x[c].values, np.log(x["pop_" + c].values * x.days.values); mu, al = fit(y, X, off, keep)
        sim = np.empty((boot, len(pan)))
        for k, d in enumerate(draws):
            r = sm.GLM(y[d], X[d], family=sm.families.NegativeBinomial(alpha=al), offset=off[d]).fit()
            for j, (a, b, _) in enumerate(pan):
                m = np.exp(X[a:b + 1] @ r.params + off[a:b + 1]); sim[k, j] = y[a:b + 1].sum() - rng.negative_binomial(1 / al, 1 / (1 + al * m)).sum()
        res[c] = [dict(obs=y[a:b + 1].sum(), exp=mu[a:b + 1].sum(), ex=(y - mu)[a:b + 1].sum(),
                       pop=x["pop_" + c].values[a:b + 1].mean(), sim=sim[:, j]) for j, (a, b, _) in enumerate(pan)]
    return pan, res, int(keep.sum())

def verdicts(res):
    rate = lambda c, j: 1e4 * res[c][j]["ex"] / res[c][j]["pop"]; rs = lambda c, j: 1e4 * res[c][j]["sim"] / res[c][j]["pop"]
    n = len(res["all"]); L = range(1, n); q = lambda s: [float(v) for v in np.nanpercentile(s, [2.5, 97.5])]; V = {}
    j = max(L, key=lambda j: rate("60p", j)); f = rate("60p", 0); l = rate("60p", j)
    V["H1"] = dict(first=f, later=l, wave=j, ratio=l / f if f > 0 else None, met=bool(l > 1.5 * f if f > 0 else l > 0),
                   diff_ci=q(np.max([rs("60p", k) for k in L], axis=0) - rs("60p", 0)), first_ci=q(rs("60p", 0)), later_ci=q(rs("60p", j)))
    j = max(L, key=lambda j: rate("0_1", j)); f, l = rate("0_1", 0), rate("0_1", j)
    V["H2"] = dict(first=f, later=l, wave=j, met=bool(f < 20 and l > 0 and l > 2 * max(f, 0)), first_ci=q(rs("0_1", 0)), later_ci=q(rs("0_1", j)))
    e = lambda c, J, k="ex": sum(res[c][i][k] for i in J); s0 = e("60p", [0]) / e("all", [0]); s1 = e("60p", L) / e("all", L)
    V["H3"] = dict(first=s0, later=s1, met=bool(s1 > s0) if e("all", [0]) > 0 else None,
                   diff_ci=q(e("60p", L, "sim") / e("all", L, "sim") - e("60p", [0], "sim") / e("all", [0], "sim")))
    j = max(L, key=lambda j: rate("20_40", j)); V["H4"] = dict(first=rate("20_40", 0), later=rate("20_40", j), met=bool(rate("20_40", j) <= rate("20_40", 0)))
    return V

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--windows", default="rule"); ap.add_argument("--boot", type=int, default=1000)
    ap.add_argument("--dk-infants", default="combined"); ap.add_argument("--dates-only", action="store_true"); a = ap.parse_args()
    out = {}
    for name in COUNTED + SEPARATE:
        x = denmark_frame(a.dk_infants) if name == "Denmark" else city_frame(name); monthly = name != "Denmark"
        W = detect(x, monthly)[0] if a.windows == "rule" else fixed(x, monthly)
        f = lambda t: t.strftime("%Y-%m" if monthly else "%Y-%m-%d")
        print(f"\n=== {name}  {len(x)} periods; waves:", ", ".join(f"{f(x.date[p])}..{f(x.date[q])}" for p, q, _ in W))
        if a.dates_only: continue
        pan, res, nb = analyse(name, x, monthly, W, a.boot, np.random.default_rng(18891894)); print("baseline periods", nb)
        for c in ALL:
            print(f"  {c:6}" + "".join(f"{100*r['ex']/r['exp']:+7.0f}% {r['ex']:+7.0f}" + (f" ({1e4*r['ex']/r['pop']:+6.1f})" if c not in ("1_5", "5_20") else " " * 9) for r in res[c]))
        o = dict(counted=name in COUNTED, waves=[[f(x.date[p]), f(x.date[q])] for p, q, _ in pan],
                 excess={c: [dict(obs=r["obs"], exp=r["exp"], excess=r["ex"], rate=1e4 * r["ex"] / r["pop"], ci=[float(v) for v in np.percentile(r["sim"], [2.5, 97.5])]) for r in res[c]] for c in ALL})
        if len(pan) >= 2 and pan[0][2] < pd.Timestamp("1890-09-01"):
            o["tests"] = verdicts(res)
            for h, v in o["tests"].items(): print("  ", h, {k: (round(z, 2) if isinstance(z, float) else [round(t, 2) for t in z] if isinstance(z, list) else z) for k, z in v.items()})
        else: print("   non-analysable: needs a first wave and a later one")
        out[name] = o
    if not a.dates_only:
        T = [o for o in out.values() if o["counted"] and "tests" in o]
        for h in ("H1", "H2", "H3", "H4"): print(h, "met in", sum(o["tests"][h]["met"] is True for o in T), "of", sum(o["tests"][h]["met"] is not None for o in T))
        json.dump(out, open(os.path.join(HERE, "data", f"results_{a.windows}{'' if a.dk_infants == 'combined' else '_' + a.dk_infants}.json"), "w"), indent=1)

if __name__ == "__main__": main()
