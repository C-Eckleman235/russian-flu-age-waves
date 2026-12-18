# Method: what to copy from Suter, and what they left open

## Suter et al. 2024's method, in full

Simple enough to reimplement from the paper alone — maybe 40 lines of R or Python.

- **Model:** Poisson regression of **monthly** deaths, with population as an **offset**, and seasonality as **monthly cyclicity via sine and cosine terms**. Not Serfling, not a moving average.
- **Baseline:** fitted on the **5 years before the epidemic**, then used to predict the counterfactual "no epidemic" expectation. (The paper doesn't name the years; the series start in 1885, so 1885–89 is my inference.)
- **Excess:** observed minus expected, reported as a percentage of expected.
- **Uncertainty:** 95% intervals by **bootstrap, 1,000 simulations**. (Methods call them prediction intervals; Table 2 calls them confidence intervals.)
- **Denominators:** Historical Statistics of Switzerland (HSSO) plus the 1888 federal census. How census years were interpolated is not described.
- **Units:** deaths per 10,000 inhabitants in the Methods, per 1,000 in the Results — **an internal inconsistency worth flagging**, possibly as a comment on the problem page.
- Software: R 4.3.1. Separate spatial analysis (local G statistic, robust regression on altitude, density, railway stations, GDP, share aged 60+, etc.) that we don't need.

**Their headline numbers, which we can target as a replication check:**
- January 1890: **+58.9% excess** (95% CI 36.6–81.0) nationally; +59.5% (35.8–87.4) across all cities.
- February 1890: **−11.8%** (−23.1 to −2.0), i.e. under-mortality after the peak.
- January 1894: **+54.9%** (30.2–82.3) nationally; +29.9% (14.2–47.9) across cities.
- ~2,700 flu deaths in 1889/90; ~2,300 in winter 1893/94; ~7,200 total 1889–1894.

## What they did *not* do — and it's our exact question

Their age analysis compares **January 1890 against 1891–1894 pooled** (Figure 5: red line 1890, grey lines 1891–94). There is **no wave-by-wave age comparison**. Their one age finding: mortality for "the age group 20–39 and older" in January 1890 sits clearly above 1891–94, and they see no raised mortality in young children in 1890 relative to later years.

And they say plainly why they stopped there:

> "For Switzerland, it is not possible to provide a clear answer to the question of multiple waves, as there were four winters with rather low flu activity between the waves."

**So Switzerland is the wrong country for the wave question**, by the authors' own assessment: a big January 1890, a big January 1894, and little in between.

**London is the right one.** Our Hanlon pull shows the opposite shape — the 1891-92 and 1895 waves were *larger* than 1890 in all-cause terms. Sharp waves mean a sharp contrast to measure. That difference in wave structure between countries is itself worth reporting.

## The plan

1. **Implement Suter's model** (Poisson + harmonic seasonality + offset, 5-year baseline, bootstrap intervals).
2. **Validate on Switzerland** using Schmid 1895, which is the source Suter digitised. Target their published figures: +58.9% for January 1890, −11.8% for February, +54.9% for January 1894. If we reproduce those, the implementation is right. This is the ideal use of Switzerland — a known answer to check against, not a new result.
3. **Run it on London**, where the wave contrast is sharp, at **weekly** resolution by age — an improvement on Suter's monthly. Denominators from the 1881, 1891 and 1901 censuses, interpolated.
4. **Pre-register** before step 5: brackets, baseline years, wave definitions, and the decision rule for "shift" versus "no shift." Note openly that London was examined first as the development set.
5. **Expand**: the KGA German volumes (re-OCR'd), Bertillon's Paris, then the individual-record countries for the birth-cohort analysis.

## Caveats on reusing their work

- **Their data and code are not actually available.** The paper's repository link, `github.com/kasparstaub/RussianfluSwitzerland`, returns nothing, and the account has no public repositories. The Zenodo deposit [10.5281/zenodo.24967429](https://zenodo.org/records/24967429) by Kaspar Staub is **annual, national-level only** (1880–2024, influenza and COVID deaths, population, annual excess) — useful background, not the age or weekly data. So Switzerland would need re-digitising from Schmid, or an email to Staub.
- They transcribed **by hand**: the acknowledgements thank two people "for their help in transcribing the historical data."
- Their stated core limitation is aggregated rather than individual data, which is precisely the gap the individual-record countries (Netherlands, Stockholm, Scania) would close.

## The repository was never public (not linkrot)

Wayback's earliest capture of `github.com/kasparstaub/RussianfluSwitzerland`, from **21 November 2024**, is already a **404** — the same month the paper came out. Software Heritage has nothing, and the account has no public repositories. So the repository was broken at or before publication rather than decaying afterwards. (The paper also prints the URL twice-concatenated in one place, which Wayback caught as a second dead variant.)

Practical consequence: **email Kaspar Staub.** It's the cheapest high-value action available, and the data plainly exists in transcribed form.

## Schmid as an OCR test case: yes, but know what it can and can't check

**What Schmid can't do: it cannot replicate Suter's all-cause excess numbers.** Their model needs monthly deaths from 1885 so it can fit a 5-year pre-epidemic baseline. Schmid's all-cause tables don't go back that far:

| Plate | Period covered |
|---|---|
| Tafel VIII — general mortality | 1888/89–1890/91 |
| Tafel IX — main causes by month | 1888–1890/91 |
| Tafel X — 15 cities, main causes | 1889–1890/91 |
| Tafel XI — weekly, 15 cities | 1889/90 and 1890/91 |
| **Tafel XIV, XV — influenza deaths** | **1889/90–1893/94** |
| **Tafel XVI, XVII — influenza mortality by age class** | **all waves to 1894** |

So the all-cause series stop around 1891, while the **influenza-death and age tables run through 1894**. The 1885–89 baseline and the 1894 all-cause data must come from Suter's other source, the Federal Health Office weekly bulletin, or from HSSO.

**What Schmid is genuinely good for: our actual question**, since Tafeln XVI and XVII give influenza mortality by age class for every wave — the comparison Suter never made.

**And it has excellent OCR checksums, courtesy of Suter quoting totals from it:**
- ~2,700 influenza deaths in 1889/90
- ~2,300 in winter 1893/94
- **~7,200 total, 1889–1894** (~240 per 100,000)
- attack rate ~61%; 700+ physicians responding to the survey

Any OCR of Schmid's tables must sum to those. That's published ground truth without needing a full replication — a rare luxury.

**But the better first OCR target is a KGA page**, for two reasons: it's the job we actually face at scale (35 dense two-page spreads), and it comes with *two* independent checks — the printed row and column totals on every page, and Connor's Chicago plain-text file, which is Google's OCR of the same volume and can be diffed against ours. Schmid's Tafel XVI is also a **graphical plate**, i.e. charts with rotated labels, which is the hardest possible OCR target and not representative. Schmid's in-text numeric tables in Chapter VIII are the fair test there.

## New source this turn

**The weekly bulletin of the Swiss Federal Health Office**, published since the mid-1880s: weekly data for the 15 largest Swiss cities, monthly by canton. This is Suter's source (b), separate from Schmid, and I haven't located a digitised copy yet.

---

## 2026-12-18 — Replication: exact, and it turns up a real problem with the intervals

Reimplemented `R/Table2.R` in Python ([replicate_suter.py](replicate_suter.py))
and checked it against their own stored model output,
`data/expected_death_all_cities.xlsx`, rather than against figures read off the
paper.

**16 cities × 72 months = 1,152 fitted values. Maximum error 0.000 %.**

| city | n | max % err | mean % err |
|---|---|---|---|
| all 16 | 72 each | 0.000 | 0.000 |

The published headline figures are the **Schweiz** (whole-country) series, not
"All cities", which is the 15-city aggregate:

| | published | Schweiz | All cities |
|---|---|---|---|
| Jan 1890 | +58.9% | **+58.9%** | +59.5% |
| Feb 1890 | −11.8% | **−11.8%** | −12.6% |
| Jan 1894 | +54.9% | **+54.9%** | +29.9% |

A trap for anyone replicating: in their *output* file `Month` is the calendar
month and `Month2` is a running 1..72 index — the opposite of the naming in the
input file.

### The method, as actually written

```
Deaths ~ Year + sin(2pi m/12) + sin(4pi m/12) + cos(2pi m/12) + cos(4pi m/12)
family = poisson, offset = log(Population)
```

Refit for every target year on a rolling five-year window. Two details matter
and neither is obvious from the paper:

1. **The window runs YEAR−4 … YEAR, so it contains the year being predicted.**
2. For target years other than 1890, the pandemic year is dropped from the
   window; for 1890 itself it is kept.

### Finding 1: including the target year shrinks the excess, a lot

Refitting with the target year held out of its own baseline:

| | their window | target year excluded |
|---|---|---|
| Schweiz Jan 1890 | +58.9% | **+72.0%** |
| Schweiz Jan 1894 | +54.9% | **+70.2%** |
| All cities Jan 1890 | +59.5% | **+78.0%** |

So their estimates are conservative by 13–19 percentage points. Defensible as
a choice, but it must be stated, and our pre-registration has to fix which
convention we use before we run anything.

### Finding 2: Poisson is the wrong variance, and it shows in their intervals

Pearson dispersion on their own fitting windows: **36.1 for Schweiz, 8.25 for
"All cities"**. Their bootstrap draws `rpois(lambda = bpred)`, which imposes
Poisson variance on the final draw, so the published 95 % prediction intervals
are too narrow.

Measured directly on the 1,024 **quiet** months in their output file (every
month outside Dec–Mar of 1889/90 and 1893/94), how often the observed count
falls outside its own 95 % interval:

| series | outside 95% PI | should be |
|---|---|---|
| Schweiz | **39.1 %** | 5 % |
| All cities | 18.8 % | 5 % |
| Zürich | 10.9 % | 5 % |
| Bern | 7.8 % | 5 % |
| Freiburg | 4.7 % | 5 % |
| **all 16 pooled** | **8.2 %** | 5 % |

The miscalibration scales with the size of the counts, which is the signature
of Poisson misspecification: Poisson variance equals the mean, so the relative
understatement grows as counts grow. The small cities are fine; the national
series is badly off.

**This settles the negative-binomial choice.** It is not a stylistic
preference — Poisson fails a calibration check on their own published output,
and fails worst exactly where we intend to work, on large-city counts.

Point estimates are unaffected: negative binomial reproduces the Poisson
predictions to the digit, because the mean model is identical. Only the
intervals change.
