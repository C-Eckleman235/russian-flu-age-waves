#!/usr/bin/env python3
"""Age-specific excess mortality by pandemic wave.

Implements the Suter et al. (2024) approach, adapted to weekly data:
a negative-binomial regression of deaths on a linear time trend and harmonic
seasonality, fitted on non-epidemic weeks, then used to predict a
counterfactual "no epidemic" series. Excess is observed minus predicted.

Two departures from Suter, both deliberate and documented in METHODOLOGY.md:

  * **Weekly, not monthly.** London's returns are weekly, and a wave that lasts
    six weeks is badly smeared by monthly bins.
  * **Negative binomial, not Poisson.** Weekly all-cause counts are
    overdispersed; a Poisson fit gives intervals that are far too narrow. The
    dispersion is estimated and reported so the choice can be checked.

No population offset is used. Denominators by age do not exist cleanly for
London in these years, and the question asked -- did the *age pattern* shift
between waves -- is answered by each group's excess relative to its own
expected level, which the trend term already absorbs. Absolute rates per 10,000
would need denominators and are deliberately not claimed here.

Usage:  python excess_model.py [--baseline suter|all] [--city london]
"""
from __future__ import annotations

import argparse
import json
import warnings

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")

DTA = "Downloaded Sources/mortality_by_cause_weekly_data.dta"

AGE_COLS = ["age_0_1", "age_1_5", "age_5_20", "age_20_40", "age_40_60", "age_60_plus"]

# Wave windows are taken from the historical literature on the pandemic in
# Britain, NOT estimated from these data. Defining waves from the same series
# you then test would let the data choose its own answer.
WAVES = {
    "W1 1889-90": ("1889-11-15", "1890-02-28"),
    "W2 1891 spring": ("1891-03-15", "1891-06-15"),
    "W3 1891-92": ("1891-12-01", "1892-02-29"),
    "W4 1893-94": ("1893-11-15", "1894-02-28"),
    "W5 1895": ("1895-01-15", "1895-04-15"),
}

STUDY = ("1884-01-01", "1896-12-31")


def load(path: str = DTA) -> pd.DataFrame:
    d = pd.read_stata(path)
    d = d[d.category == "ALL_CAUSES"].copy()
    d["date"] = pd.to_datetime(d["date"])
    d = d[(d.date >= STUDY[0]) & (d.date <= STUDY[1])]
    d = d.groupby("date", as_index=False)[AGE_COLS + ["age_all"]].sum()
    return d.sort_values("date").reset_index(drop=True)


def design(dates: pd.Series, n_harmonics: int = 2) -> pd.DataFrame:
    t = (dates - pd.Timestamp(STUDY[0])).dt.days.to_numpy() / 365.25
    X = {"const": np.ones(len(t)), "t": t}
    doy = dates.dt.dayofyear.to_numpy() / 365.25
    for k in range(1, n_harmonics + 1):
        X[f"sin{k}"] = np.sin(2 * np.pi * k * doy)
        X[f"cos{k}"] = np.cos(2 * np.pi * k * doy)
    return pd.DataFrame(X, index=dates.index)


def epidemic_mask(dates: pd.Series) -> np.ndarray:
    """True for weeks inside any wave window (plus a two-week margin)."""
    m = np.zeros(len(dates), bool)
    for a, b in WAVES.values():
        m |= ((dates >= pd.Timestamp(a) - pd.Timedelta(weeks=2)) &
              (dates <= pd.Timestamp(b) + pd.Timedelta(weeks=2))).to_numpy()
    return m


def fit_predict(d: pd.DataFrame, col: str, baseline: str):
    import statsmodels.api as sm

    X = design(d["date"])
    y = d[col].to_numpy(float)
    epi = epidemic_mask(d["date"])

    if baseline == "suter":
        # Suter's choice: the five years before the pandemic only.
        train = (d["date"] < pd.Timestamp("1889-11-15")).to_numpy().copy()
    else:
        # All weeks outside a wave window, across the whole study period.
        train = (~epi).copy()
    train &= np.isfinite(y)

    m = sm.GLM(y[train], X[train], family=sm.families.NegativeBinomial(alpha=1.0))
    res = m.fit()
    # re-estimate alpha from the Pearson dispersion, then refit once
    alpha = max(1e-6, (res.pearson_chi2 / res.df_resid - 1) / max(res.mu.mean(), 1e-9))
    res = sm.GLM(y[train], X[train],
                 family=sm.families.NegativeBinomial(alpha=alpha)).fit()
    pred = np.asarray(res.predict(X), dtype=float)
    return pred, res, alpha, train


def run(baseline: str = "suter", n_boot: int = 1000, seed: int = 20261217):
    d = load()
    rng = np.random.default_rng(seed)
    print(f"London, {d.date.min():%Y-%m-%d} to {d.date.max():%Y-%m-%d}, "
          f"{len(d)} weeks | baseline = {baseline}\n")

    out = {}
    for col in AGE_COLS + ["age_all"]:
        pred, res, alpha, train = fit_predict(d, col, baseline)
        obs = d[col].to_numpy(float)
        row = {"alpha": round(float(alpha), 4), "train_weeks": int(train.sum())}
        for name, (a, b) in WAVES.items():
            w = ((d.date >= a) & (d.date <= b)).to_numpy()
            O, E = obs[w].sum(), pred[w].sum()
            # parametric bootstrap over the counterfactual
            sims = rng.negative_binomial(
                n=np.maximum(1 / alpha, 1e-6),
                p=1 / (1 + alpha * pred[w][None, :]),
                size=(n_boot, int(w.sum()))).sum(axis=1) if alpha > 0 else None
            lo, hi = (np.percentile(O - sims, [2.5, 97.5]) if sims is not None
                      else (np.nan, np.nan))
            row[name] = {"obs": int(O), "exp": round(float(E), 1),
                         "excess": round(float(O - E), 1),
                         "pct": round(float(100 * (O - E) / E), 1),
                         "ci": [round(float(lo), 1), round(float(hi), 1)]}
        out[col] = row

    hdr = f"{'age group':12}" + "".join(f"{w:>16}" for w in WAVES)
    print(hdr); print("-" * len(hdr))
    for col in AGE_COLS + ["age_all"]:
        line = f"{col:12}"
        for w in WAVES:
            line += f"{out[col][w]['pct']:>15.1f}%"
        print(line)
    print("\n(% excess over the model's counterfactual; negative = fewer deaths than expected)")

    print("\nShare of each wave's total excess, by age:")
    print(hdr); print("-" * len(hdr))
    for col in AGE_COLS:
        line = f"{col:12}"
        for w in WAVES:
            tot = sum(max(out[c][w]["excess"], 0) for c in AGE_COLS)
            sh = 100 * max(out[col][w]["excess"], 0) / tot if tot > 0 else float("nan")
            line += f"{sh:>15.1f}%"
        print(line)

    json.dump(out, open(f"excess_london_{baseline}.json", "w"), indent=1)
    print(f"\nwrote excess_london_{baseline}.json")
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--baseline", default="suter", choices=["suter", "all"])
    ap.add_argument("--boot", type=int, default=1000)
    run(ap.parse_args().baseline, ap.parse_args().boot)
