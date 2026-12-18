"""Reproduce Suter et al. 2024's expected-deaths model from their own data.

Their R is in R/Table2.R and its output is stored in
data/expected_death_all_cities.xlsx, so this can be checked against their
actual fitted values rather than against figures read off a published table.

The method, exactly as written there:
  Deaths ~ Year + sin(2pi m/12) + sin(4pi m/12) + cos(2pi m/12) + cos(4pi m/12)
  Poisson, offset log(Population), refit for every target year on a rolling
  five-year window -- which runs YEAR-4 .. YEAR and therefore CONTAINS the
  year being predicted. For target years other than 1890 the pandemic year is
  dropped from the window; for 1890 itself it is kept.
"""
import sys, numpy as np, pandas as pd, statsmodels.api as sm
from pathlib import Path

REPO = Path("Downloaded Sources/staub_repo/RussianfluSwitzerland-main")
PAN = 1890
SMOOTH = 5


def design(d):
    m = d["Month"].to_numpy(float)
    return pd.DataFrame({
        "const": 1.0,
        "Year": d["Year"].to_numpy(float),
        "si_one": np.sin(2 * np.pi * m / 12),
        "si_two": np.sin(4 * np.pi * m / 12),
        "co_one": np.cos(2 * np.pi * m / 12),
        "co_two": np.cos(4 * np.pi * m / 12),
    }, index=d.index)


def city(dat, pop, name, family="poisson"):
    d = dat[dat.City == name].merge(pop[pop.City == name], on=["City", "Year"])
    d = d.rename(columns={"Month": "Month_name", "Month2": "Month"})
    d["Deaths"] = d["Deaths"].round().astype("Int64")
    d = d.dropna(subset=["Deaths", "Population"]).sort_values(["Year", "Month"])
    out = []
    for year in range(d.Year.min() + SMOOTH, d.Year.max() + 1):
        w = d[(d.Year >= year + 1 - SMOOTH) & (d.Year < year + 1)]
        if year != PAN:
            w = w[w.Year != PAN]
        tgt = d[d.Year == year]
        if w.empty or tgt.empty:
            continue
        fam = (sm.families.Poisson() if family == "poisson"
               else sm.families.NegativeBinomial(alpha=1.0))
        res = sm.GLM(w["Deaths"].astype(float), design(w), family=fam,
                     offset=np.log(w["Population"].astype(float))).fit()
        if family != "poisson":
            a = max(res.pearson_chi2 / res.df_resid - 1, 1e-6) / res.mu.mean()
            res = sm.GLM(w["Deaths"].astype(float), design(w),
                         family=sm.families.NegativeBinomial(alpha=a),
                         offset=np.log(w["Population"].astype(float))).fit()
        pred = np.asarray(res.predict(design(tgt),
                                      offset=np.log(tgt["Population"].astype(float))),
                          dtype=float)
        out.append(pd.DataFrame({"Year": tgt.Year.to_numpy(),
                                 "Month": tgt.Month.to_numpy(),
                                 "Deaths": tgt.Deaths.to_numpy(),
                                 "mine": pred}))
    return pd.concat(out, ignore_index=True) if out else pd.DataFrame()


def main():
    fam = sys.argv[1] if len(sys.argv) > 1 else "poisson"
    dat = pd.read_excel(REPO / "data_raw" / "MonthsDeathsExcess18841894.xlsx")
    pop = pd.read_excel(REPO / "data_raw" / "PopulationCities.xlsx")
    theirs = pd.read_excel(REPO / "data" / "expected_death_all_cities.xlsx")
    # In their OUTPUT file Month is the calendar month and Month2 is a running
    # 1..72 index -- the opposite of the input file's naming.
    rows = []
    for name in sorted(theirs.City.unique()):
        mine = city(dat, pop, name, fam)
        if mine.empty:
            continue
        t = theirs[theirs.City == name][["Year", "Month", "pred"]].copy()
        t.columns = ["Year", "Month", "theirs"]
        j = mine.merge(t, on=["Year", "Month"], suffixes=("", "_t"))
        if j.empty:
            continue
        rel = (j["mine"] - j["theirs"]) / j["theirs"] * 100
        rows.append((name, len(j), rel.abs().max(), rel.abs().mean()))
    print(f"model: {fam}\n{'city':16}{'n':>5}{'max %err':>10}{'mean %err':>11}")
    for r in rows:
        print(f"{r[0]:16}{r[1]:>5}{r[2]:>10.3f}{r[3]:>11.3f}")
    print("\nAll cities, 1890 and 1894, excess vs their expected:")
    mine = city(dat, pop, "All cities", fam)
    t = theirs[theirs.City == "All cities"][["Year", "Month", "pred"]].copy()
    t.columns = ["Year", "Month", "pred"]
    j = mine.merge(t, on=["Year", "Month"])
    for y in (1890, 1894):
        s = j[j.Year == y]
        for _, r in s.iterrows():
            if r.Month in (1, 2, 3, 12):
                em = (r.Deaths - r["mine"]) / r["mine"] * 100
                et = (r.Deaths - r["pred"]) / r["pred"] * 100
                print(f"  {y}-{int(r.Month):02d}  obs {int(r.Deaths):5}  "
                      f"mine {r['mine']:8.1f} ({em:+6.1f}%)  "
                      f"theirs {r['pred']:8.1f} ({et:+6.1f}%)")


if __name__ == "__main__":
    main()
