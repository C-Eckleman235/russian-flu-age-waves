"""Prereg 04: did deaths tilt towards over-60s between 1889-90 and 1891-92, from yearly deaths by age?
Usage: python yearly_test.py [--check]   (--check runs Norway and Denmark only, whose answers were already known)
Input: Downloaded Sources/hmd/annual_bands.csv with country,y,d20,d60,e20,e60 (HMD Deaths_1x1 and Exposures_1x1, totals, ages 20-59 and 60+)."""
import json, os, sys
import numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "Downloaded Sources", "hmd")
TEST = ["FIN", "NLD", "BEL", "FRATNP", "ITA", "CHE", "GBRTENW", "GBR_SCO"]; KNOWN = ["NOR", "DNK"]
FLU = set(range(1889, 1896)); FIRST, LAST = 1850, 1913; WAR = {"FRATNP": {1870, 1871}}

def stats(d, T, base="trend", first=(-1, 0)):
    """T plays 1890. Tilt and old-age change, in log units: later pair (T+1, T+2) minus first pair (T-1, T)."""
    b = list(range(T - 11, T - 1)) if base == "trend" else list(range(T - 6, T - 1)); w = list(range(T - 1, T + 3)); e = {}
    if any(y not in d.index for y in b + w): return None
    for g in ("60", "20"):
        r = np.log(d["d" + g] / d["e" + g]); c = np.polyfit(np.array(b) - T, r[b], 1 if base == "trend" else 0); e[g] = {y - T: r[y] - np.polyval(c, y - T) for y in w}
    ch = lambda g: (e[g][1] + e[g][2]) / 2 - np.mean([e[g][k] for k in first])
    return dict(tilt=ch("60") - ch("20"), old=ch("60"), adult=ch("20"), yearly={g: {T + k: round(float(v), 4) for k, v in e[g].items()} for g in e})

def placebos(X, base, first):
    R = []
    for c, d in X.items():
        for T in range(FIRST, LAST):
            used = set(range(T - 11, T + 3))
            if used & (FLU | WAR.get(c, set())) or min(used) < FIRST or max(used) > LAST: continue
            s = stats(d, T, base, first)
            if s: R.append((c, T, s["tilt"], s["old"]))
    return pd.DataFrame(R, columns=["c", "T", "tilt", "old"])

def verdict(v, cut):
    v = np.asarray(v); up, clear = (v > 0).mean(), (v > cut).mean()
    return "supported" if up >= 2 / 3 and clear >= 3 / 8 else "points the other way" if up <= 1 / 3 else "not supported"

def run(X, base="trend", first=(-1, 0)):
    p = placebos(X, base, first); o = dict(base=base, first=list(first), placebo_n=len(p), countries={})
    for k in ("tilt", "old"):
        cut = float(p[k].quantile(.95)); S = {c: stats(d, 1890, base, first) for c, d in X.items()}; v = [S[c][k] for c in X]
        J = [verdict(g[k], cut) for _, g in p.groupby("T") if len(g) >= 0.6 * len(X)]
        o[k] = dict(cut95=cut, placebo_mean=float(p[k].mean()), placebo_sd=float(p[k].std()), up=int(sum(a > 0 for a in v)), clear=int(sum(a > cut for a in v)), n=len(v),
                    verdict=verdict(v, cut), false_alarms=f"{J.count('supported')} of {len(J)} placebo years")
        for c in X: o["countries"].setdefault(c, {}).update({k: float(S[c][k]), k + "_clear": bool(S[c][k] > cut), "adult": float(S[c]["adult"]), "yearly": S[c]["yearly"]})
    return o

if __name__ == "__main__":
    chk = "--check" in sys.argv; f = pd.read_csv(os.path.join(D, "annual_nor_dnk_to_1913.csv" if chk else "annual_bands.csv"))
    X = {c: f[f.country == c].set_index("y") for c in (KNOWN if chk else TEST)}; out = {}
    for name, a in dict(primary={}, flat_baseline=dict(base="flat"), first_is_1890_only=dict(first=(0,))).items():
        o = out[name] = run(X, **a); print(f"\n== {name}: {o['placebo_n']} placebo windows")
        for c, r in o["countries"].items(): print(f"  {c:8} tilt {r['tilt']:+.3f}{'*' if r['tilt_clear'] else ' '}  over-60s {r['old']:+.3f}{'*' if r['old_clear'] else ' '}  20-59 {r['adult']:+.3f}")
        for k in ("tilt", "old"): print(f"  {k}: up in {o[k]['up']} of {o[k]['n']}, clear in {o[k]['clear']} (cut {o[k]['cut95']:+.3f}) -> {o[k]['verdict']}; false alarms {o[k]['false_alarms']}")
    if not chk: json.dump(out, open(os.path.join(H, "data", "results_yearly.json"), "w", newline="\n"), indent=1)
