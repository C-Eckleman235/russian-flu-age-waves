#!/usr/bin/env python3
"""Which causes drive each wave's excess, and what is going on in W4 1893-94?

W4 was the one wave whose excess skewed young. Either that is a real feature of
that wave, or a childhood-infection epidemic is sitting inside the window and
contaminating it. The cause-specific series can tell those apart: if measles,
scarlet fever or whooping cough account for the young excess, it is
contamination; if it is respiratory, it is influenza.
"""
import numpy as np
import pandas as pd
import warnings
warnings.filterwarnings("ignore")

from excess_model import DTA, WAVES, STUDY, AGE_COLS, design, epidemic_mask

CHILD_INFECTIONS = {"MEASLES", "SCARLET_FEVER", "WHOOPING_COUGH", "SMALLPOX"}
RESPIRATORY = {"BRONCHITIS", "PNEUMONIA", "RESPIRATORY"}


def load_by_cause():
    d = pd.read_stata(DTA)
    d["date"] = pd.to_datetime(d["date"])
    d = d[(d.date >= STUDY[0]) & (d.date <= STUDY[1])]
    d = d[d.category != "ALL_CAUSES"]
    return d


def excess_for(series: pd.DataFrame, col: str):
    """series: date + col, one row per week. Returns dict wave -> (obs, exp)."""
    import statsmodels.api as sm
    s = series.groupby("date", as_index=False)[col].sum().sort_values("date")
    X = design(s["date"])
    y = s[col].to_numpy(float)
    train = (~epidemic_mask(s["date"])).copy() & np.isfinite(y)
    if train.sum() < 50 or y[train].sum() < 50:
        return None
    res = sm.GLM(y[train], X[train], family=sm.families.NegativeBinomial(alpha=1.0)).fit()
    a = max(1e-6, (res.pearson_chi2 / res.df_resid - 1) / max(res.mu.mean(), 1e-9))
    res = sm.GLM(y[train], X[train], family=sm.families.NegativeBinomial(alpha=a)).fit()
    pred = np.asarray(res.predict(X), float)
    out = {}
    for name, (lo, hi) in WAVES.items():
        w = ((s.date >= lo) & (s.date <= hi)).to_numpy()
        out[name] = (float(y[w].sum()), float(pred[w].sum()))
    return out


def main():
    d = load_by_cause()
    cats = sorted(d.category.unique())

    print("=== Excess by cause, all ages (% over counterfactual) ===")
    hdr = f"{'category':20}" + "".join(f"{w:>15}" for w in WAVES)
    print(hdr); print("-" * len(hdr))
    rows = {}
    for c in cats:
        r = excess_for(d[d.category == c], "age_all")
        if not r:
            continue
        rows[c] = r
        line = f"{c:20}"
        for w in WAVES:
            o, e = r[w]
            line += f"{100*(o-e)/e:>14.0f}%" if e > 0 else f"{'-':>15}"
        print(line)

    print("\n=== W4 1893-94: who is dying young, and of what? ===")
    young = ["age_0_1", "age_1_5"]
    print(f"{'category':20}{'W1':>10}{'W3':>10}{'W4':>10}{'W5':>10}   (excess deaths, ages 0-5)")
    tot = {}
    for c in cats:
        sub = d[d.category == c]
        r0 = excess_for(sub, "age_0_1"); r1 = excess_for(sub, "age_1_5")
        if not r0 and not r1:
            continue
        vals = {}
        for w in WAVES:
            v = 0.0
            for r in (r0, r1):
                if r: v += r[w][0] - r[w][1]
            vals[w] = v
        if max(abs(v) for v in vals.values()) < 20:
            continue
        tot[c] = vals
        print(f"{c:20}" + "".join(f"{vals[w]:>10.0f}" for w in
              ("W1 1889-90","W3 1891-92","W4 1893-94","W5 1895")))

    ci = sum(v["W4 1893-94"] for c, v in tot.items() if c in CHILD_INFECTIONS)
    rs = sum(v["W4 1893-94"] for c, v in tot.items() if c in RESPIRATORY)
    allw4 = sum(v["W4 1893-94"] for v in tot.values())
    print(f"\nW4 ages 0-5 excess: childhood infections {ci:.0f}, "
          f"respiratory {rs:.0f}, total listed {allw4:.0f}")
    if allw4:
        print(f"  childhood infections = {100*ci/allw4:.0f}% of the young excess")
        print(f"  respiratory          = {100*rs/allw4:.0f}%")


if __name__ == "__main__":
    main()
