"""Detect waves per population, exactly by the rule frozen in
prereg/01-age-shift-across-waves.md section 7.

  1. Fit the spec to ALL-AGE deaths, iterating: fit on all periods, mark
     periods above the 95% upper bound, refit excluding them, repeat until
     the marked set is stable (at most five iterations).
  2. A wave is a maximal run of >=3 consecutive weeks above the upper bound,
     with its midpoint between 1 October and 31 May.
  3. Runs separated by fewer than 3 weeks are merged.
  4. The first wave is the earliest whose midpoint is on or after 1 Oct 1889.
  5. Waves are compared across populations by CALENDAR PERIOD, never ordinal.

The series used here is all-age, which is not the outcome: the hypotheses
concern how excess distributes ACROSS ages. The residual circularity is
stated in the prereg.
"""
import numpy as np, pandas as pd, statsmodels.api as sm

MAX_ITER, MIN_RUN, MERGE_GAP = 5, 3, 3
SEASON_START, SEASON_END = (10, 1), (5, 31)
FIRST_WAVE_FROM = pd.Timestamp("1889-10-01")

def design(dates, n_harmonics=2):
    t = pd.to_datetime(pd.Series(dates)).reset_index(drop=True)
    doy = t.dt.dayofyear / 365.25
    X = {"const": 1.0, "t": (t - t.min()).dt.days / 365.25}
    for k in range(1, n_harmonics + 1):
        X[f"sin{k}"] = np.sin(2 * np.pi * k * doy)
        X[f"cos{k}"] = np.cos(2 * np.pi * k * doy)
    return pd.DataFrame(X)

def _fit(y, X, off, keep):
    m = sm.GLM(y[keep], X[keep], family=sm.families.NegativeBinomial(alpha=1.0),
               offset=off[keep]).fit()
    alpha = max(1e-6, (((y[keep] - m.fittedvalues) ** 2 - m.fittedvalues)
                       / m.fittedvalues ** 2).mean())
    return sm.GLM(y[keep], X[keep], family=sm.families.NegativeBinomial(alpha=alpha),
                  offset=off[keep]).fit(), alpha

def detect(dates, deaths, population, n_harmonics=2):
    """Returns (waves, frame). Each wave: start, end, midpoint, n_periods, excess."""
    d = pd.DataFrame({"date": pd.to_datetime(dates), "y": np.asarray(deaths, float),
                      "pop": np.asarray(population, float)}).dropna().sort_values("date")
    d = d[d.y >= 0].reset_index(drop=True)
    X, off, y = design(d.date, n_harmonics), np.log(d["pop"].values), d["y"].values
    keep = np.ones(len(d), bool)
    for _ in range(MAX_ITER):
        res, alpha = _fit(y, X, off, keep)
        mu = res.predict(X, offset=off)
        # NB 95% upper bound, variance mu + alpha*mu^2
        from scipy import stats
        n = 1.0 / alpha; p = n / (n + mu)
        hi = stats.nbinom.ppf(0.95, n, p)
        new = ~(y > hi)
        if (new == keep).all(): break
        keep = new
    d["expected"], d["upper"], d["above"] = mu, hi, y > hi
    runs, i = [], 0
    while i < len(d):
        if d.above.iloc[i]:
            j = i
            while j + 1 < len(d) and d.above.iloc[j + 1]: j += 1
            runs.append([i, j]); i = j + 1
        else: i += 1
    merged = []
    for r in runs:
        if merged and r[0] - merged[-1][1] - 1 < MERGE_GAP: merged[-1][1] = r[1]
        else: merged.append(r)
    waves = []
    for a, b in merged:
        if b - a + 1 < MIN_RUN: continue
        s, e = d.date.iloc[a], d.date.iloc[b]
        mid = s + (e - s) / 2
        md, mm = mid.day, mid.month
        in_season = (mm, md) >= SEASON_START or (mm, md) <= SEASON_END
        if not in_season: continue
        waves.append(dict(start=s, end=e, midpoint=mid, n=b - a + 1,
                          observed=int(d.y.iloc[a:b+1].sum()),
                          expected=float(d.expected.iloc[a:b+1].sum()),
                          excess=int(round(d.y.iloc[a:b+1].sum() - d.expected.iloc[a:b+1].sum()))))
    pandemic = [w for w in waves if w["midpoint"] >= FIRST_WAVE_FROM]
    return pandemic, d, waves
