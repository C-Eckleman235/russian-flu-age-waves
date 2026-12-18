#!/usr/bin/env python3
"""Annual population of London by age band, 1884-1896.

Source: Ninth Annual Report of the Medical Officer of Health of the
Administrative County of London, 1900 (Wellcome Library MOH collection,
b18252497), which prints

  * enumerated population of the administrative county at each census, and
  * "Proportion of population at different ages ... (All ages taken as
    10,000)" for 1861-1901, separately for males and females.

Geography matches Hanlon's mortality data, which comes from the Registrar
General's weekly returns for London -- the same administrative county. That
match is the reason for preferring this over national figures.

Two approximations, both flagged because they are assumptions and not data:

  A. The report's youngest band is 0-5; Hanlon splits 0-1 from 1-5. Infants are
     taken as 22% of the 0-5 band. With roughly constant births and heavy
     infant mortality, each successive year of age is smaller, so the share
     exceeds a flat 20%. Sensitivity: 20-24% moves the 0-1 denominator by about
     +-9%, and nothing else.
  B. Hanlon's 20-40 and 40-60 cut across the report's 35-45 band, which is
     split evenly. Within-band uniformity is a weak assumption over ten years
     of age but affects only the boundary.
"""
import numpy as np
import pandas as pd

CENSUS_TOTAL = {1881: 3_834_194, 1891: 4_232_118, 1901: 4_543_436}

BAND_EDGES = [0, 5, 10, 15, 20, 25, 35, 45, 55, 65, 75, 85, 100]
PER10K = {   # per 10,000 of that sex, from the MOH report
    "m": {1881: [1383,1158,999,955,980,1653,1237,822,506,234,66,7],
          1891: [1252,1135,1035,992,975,1676,1237,870,496,253,71,8],
          1901: [1157,1028,969,976,1015,1735,1310,911,554,257,80,8]},
    "f": {1881: [1230,1048,925,976,1035,1705,1232,856,569,305,105,14],
          1891: [1136,1028,946,988,1055,1728,1231,880,553,326,113,16],
          1901: [1034,929,885,973,1088,1828,1296,912,589,325,124,17]},
}
# London had more women than men throughout; the 1891 census county ratio was
# about 1.11 females per male. Held constant: it moves slowly and the two sexes'
# age distributions are similar enough that the blend is insensitive to it.
F_PER_M = 1.11

INFANT_SHARE_OF_0_4 = 0.22


def persons_per10k(year: int) -> np.ndarray:
    """Blend the sexes, interpolating proportions linearly between censuses."""
    cens = sorted(PER10K["m"])
    yr = min(max(year, cens[0]), cens[-1])
    lo = max([c for c in cens if c <= yr])
    hi = min([c for c in cens if c >= yr])
    w = 0.0 if hi == lo else (yr - lo) / (hi - lo)
    out = []
    for sex, weight in (("m", 1.0), ("f", F_PER_M)):
        a = np.array(PER10K[sex][lo], float)
        b = np.array(PER10K[sex][hi], float)
        out.append(weight * ((1 - w) * a + w * b))
    tot = out[0] + out[1]
    return tot / tot.sum()


def total_population(year: int) -> float:
    """Log-linear interpolation between censuses, matching how the Registrar
    General estimated inter-censal populations."""
    cens = sorted(CENSUS_TOTAL)
    if year <= cens[0]:
        lo, hi = cens[0], cens[1]
    elif year >= cens[-1]:
        lo, hi = cens[-2], cens[-1]
    else:
        lo = max(c for c in cens if c <= year)
        hi = min(c for c in cens if c >= year)
    if lo == hi:
        return float(CENSUS_TOTAL[lo])
    r = (np.log(CENSUS_TOTAL[hi]) - np.log(CENSUS_TOTAL[lo])) / (hi - lo)
    return float(CENSUS_TOTAL[lo] * np.exp(r * (year - lo)))


def hanlon_bands(year: int) -> dict:
    """Population in Hanlon's six age bands."""
    p = persons_per10k(year) * total_population(year)
    b = dict(zip(BAND_EDGES[:-1], p))          # keyed by band start age
    age_0_5 = b[0]
    return {
        "age_0_1":     age_0_5 * INFANT_SHARE_OF_0_4,
        "age_1_5":     age_0_5 * (1 - INFANT_SHARE_OF_0_4),
        "age_5_20":    b[5] + b[10] + b[15],
        "age_20_40":   b[20] + b[25] + 0.5 * b[35],
        "age_40_60":   0.5 * b[35] + b[45] + 0.5 * b[55],
        "age_60_plus": 0.5 * b[55] + b[65] + b[75] + b[85],
    }


def table(years=range(1884, 1897)) -> pd.DataFrame:
    return pd.DataFrame({y: hanlon_bands(y) for y in years}).T.rename_axis("year")


if __name__ == "__main__":
    t = table()
    print("London, Administrative County — population by age band\n")
    print((t / 1000).round(1).to_string())
    print(f"\ntotals: 1884 {total_population(1884):,.0f}   "
          f"1891 {total_population(1891):,.0f} (census 4,232,118)   "
          f"1896 {total_population(1896):,.0f}")
    print(f"\n60+ share of population: 1884 "
          f"{100*t.loc[1884,'age_60_plus']/t.loc[1884].sum():.2f}%  -> 1896 "
          f"{100*t.loc[1896,'age_60_plus']/t.loc[1896].sum():.2f}%")
