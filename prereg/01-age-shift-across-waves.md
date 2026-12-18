# Prereg 01: did the age groups most at risk change between waves of the Russian flu?

**Status:** draft
**Data covered:** age-stratified all-cause mortality, 1884–1896, for every city
or country in the sources listed below *except London*.
**Data already seen:** London 1884–1896 (Hanlon) in full, age-specific excess
included — it is the proof of concept and is excluded from every test here.
Switzerland's published aggregate figures are seen (we reproduced them exactly);
its age-stratified weekly series has been opened and its columns and coverage
checked, but no excess has been computed from it. The German KGA tables have
been OCR'd, parsed and arithmetic-checked; no excess has been computed from
them.

---

## 1. Question

Within a single population, did the **distribution of excess mortality across
age groups** change from the first wave of the 1889–1894 pandemic to later
waves?

This is a question about *composition*, not about whether excess occurred.

## 2. Where the hypotheses come from

From London, analysed exploratorily and reported in
[METHODOLOGY.md](../METHODOLOGY.md). Excess deaths per 10,000 living, `all`
baseline:

| age | W1 1889–90 | W2 1891 | W3 1891–92 | W4 1893–94 | W5 1895 |
|---|---|---|---|---|---|
| 0–1 | **−2.3** | 33.6 | 91.4 | 73.7 | 84.3 |
| 20–40 | 5.7 | 6.2 | 3.9 | 3.9 | 3.0 |
| 40–60 | 17.1 | 22.6 | 22.4 | 6.2 | 18.6 |
| **60+** | **34.1** | 108.3 | 122.9 | 30.0 | **123.4** |
| all ages | 7.1 | 14.0 | 18.5 | 8.6 | 14.3 |

Two shifts, and they are separate claims: the elderly rate roughly **tripled**
after the first wave, and infants were **spared outright** in the first wave
(a negative excess) then hit hard in every wave after.

## 3. Hypotheses and predictions

Stated per population, with London's own values as the benchmark.

**H1 (elderly, primary).** The 60+ excess death rate per 10,000 living is
higher in the highest later wave than in the first wave.
*Prediction:* ratio > 1.5 in **at least two thirds** of analysable
populations. London's ratio was 3.6.

**H2 (infants, primary).** First-wave infant (0–1) excess is near zero or
negative, and positive in later waves.
*Prediction:* first-wave 0–1 excess rate below 20 per 10,000 in at least two
thirds of populations, and at least double that in the highest later wave.
London: −2.3, then 91.4.

**H3 (composition, primary).** The 60+ share of all-age excess rises from the
first wave to later waves.
*Prediction:* a rise in at least two thirds of populations. London: ~31 % to
~56 %.

**H4 (working ages, secondary).** The 20–40 excess rate does not rise across
waves. London drifted down, 5.7 to 3.0.

**H5 (ageing is not the explanation, secondary).** The change in each
population's 60+ *population share* between the first and last wave is at
least five times smaller, in relative terms, than the change in its 60+ share
of excess. London: 2.4 % against ~81 %.

## 4. Populations and inclusion rules, applied in order

1. The source must give deaths **by age group** at monthly resolution or finer,
   for **at least two distinct waves**.
2. There must be at least **three pre-pandemic years** (ending 1889) on the
   same age schema, to fit a baseline.
3. Population denominators by age must exist for the same geography, from a
   census, an official estimate, or recovery from a printed rate.
4. Parsed tables must pass **at least 90 % of the printed arithmetic checks**
   for that population, with failures logged.
5. **London is excluded** from every confirmatory test and reported separately.

Expected to qualify, subject to rule 4: the German KGA cities (Berlin,
Hamburg, Munich, Dresden, Leipzig, Breslau, Cologne, Nuremberg, Aachen and
others, plus the foreign cities the series carries), and Switzerland pooled
across its 15 cities. We will not know the final list until the rules are
applied, and the list is fixed by the rules rather than chosen.

## 5. Variables

- **Outcome:** deaths in an age group in a period, all causes.
- **Age schema (fixed now):** **0–1, 1–5, 5–20, 20–40, 40–60, 60+.** Every
  source collapses onto it exactly, with no interpolation:

  | ours | London (Hanlon) | Switzerland | Germany (KGA) |
  |---|---|---|---|
  | 0–1 | 0–1 | 0-1 | 0–1 ehel + unehel |
  | 1–5 | 1–5 | 1-4 | 1–5 ehel + unehel |
  | 5–20 | 5–20 | 5-19 | 5–10 + 10–15 + 15–20 |
  | 20–40 | 20–40 | 20-39 | 20–30 + 30–40 |
  | 40–60 | 40–60 | 40-59 | 40–60 |
  | 60+ | 60+ | 60-79 + 80+ | 60–80 + 80+ |

- **Denominator:** population in the age group, linearly interpolated between
  censuses; for German cities, the mid-year total recovered by inverting the
  printed death-rate column, with the age split taken from the nearest census.
- **Units:** excess deaths per 10,000 living, and excess as a share of the
  population's all-age excess in the same wave.
- **Sex:** pooled. Sex-specific results are exploratory and will be labelled so.

## 6. Primary specification

Negative-binomial GLM per population per age group:

```
deaths ~ 1 + t + sin(2*pi*doy/365) + cos(2*pi*doy/365)
           + sin(4*pi*doy/365) + cos(4*pi*doy/365)
offset = log(population)
family = NegativeBinomial, alpha re-estimated from Pearson dispersion, refit once
```

- `t` is linear time; two harmonics for seasonality.
- **Baseline window:** all periods in 1884–1896 *not* inside a wave window or
  its two-period margin — the `all` baseline. Chosen over Suter's pre-1889-only
  window because extrapolating a linear trend five or more years past its data
  inflated London's late-wave excess (W5 43 % against 28 %).
- **The target period is excluded from its own baseline.** Suter et al. include
  it, which shrinks their Swiss estimates by 13–19 percentage points
  (Jan 1890 +58.9 % against +72.0 % held out). We exclude; this is declared,
  not discovered.
- **Negative binomial, not Poisson.** On Suter et al.'s own published output,
  observed deaths fall outside their 95 % Poisson prediction intervals in
  **39.1 %** of quiet months for the national series and 18.8 % for the
  15-city aggregate, against a nominal 5 %. The miscalibration scales with
  count size, the signature of Poisson misspecification. Point estimates are
  unaffected.
- Excess = observed − expected, summed over the periods of a wave.

## 7. How waves are defined

The literature does not agree on wave boundaries and they genuinely differ by
region, so fixed calendar windows cannot be taken from it. Waves are therefore
detected **per population**, by a rule fixed here, from the **all-age** series
— which is not the outcome, since the hypotheses concern how excess
distributes across ages.

1. Fit the specification above to all-age deaths, iterating: fit on all
   periods, mark periods above the 95 % upper bound, refit excluding them,
   repeat until the marked set is stable (at most five iterations).
2. A **wave** is a maximal run of at least 3 consecutive weeks, or 2
   consecutive months, above the upper bound, with its midpoint between
   1 October and 31 May.
3. Runs separated by fewer than 3 weeks, or 1 month, are merged.
4. Waves are numbered chronologically within a population. **The first wave is
   the earliest wave whose midpoint falls on or after 1 October 1889.** Any
   earlier wave is a pre-pandemic epidemic and is excluded.
5. Waves are compared **across** populations by calendar period, never by
   ordinal number, since cities were hit in different years.

**Residual circularity, stated:** the all-age series is the sum of the age
series, so window selection is not strictly independent of the outcome. It is
blind to age *composition*, which is what the hypotheses are about. Fixed
calendar windows (1889-11-15/1890-02-28, 1891-03-15/1891-06-15,
1891-12-01/1892-02-29, 1893-11-15/1894-02-28, 1895-01-15/1895-04-15) are
pre-registered here as a sensitivity analysis.

## 8. Inference

- 95 % intervals by parametric bootstrap, 1,000 draws from the fitted negative
  binomial, resampling the baseline rows as Suter et al. do.
- Hypotheses are evaluated by the **count of populations** meeting each
  prediction, not by pooling, because the populations are not exchangeable.
- No multiplicity correction on the three primary hypotheses: each is a
  separate pre-stated claim, and the two-thirds thresholds are the test.
- A population whose intervals cannot be computed (too few baseline periods
  after exclusions) is reported as non-analysable, not as a failure.

## 9. What would count as wrong

**H1 refuted** if the 60+ ratio exceeds 1.5 in fewer than a third of
populations. **H2 refuted** if first-wave infant excess exceeds 20 per 10,000
in more than half. **H3 refuted** if the 60+ share of excess falls, or is flat
within its interval, in a majority.

The hypotheses would also be **undermined without being refuted** if the
pattern held only where the first wave's early weeks are missing from the
data, which would make it an artefact of truncation rather than a real shift.
We will report first-wave coverage for every population.

## 10. Known risks

- **Switzerland's series begins 29 December 1889**, so the front edge of its
  first wave is missing; its first-wave estimates are a partial-wave
  undercount and will be labelled so. This is exactly the truncation artefact
  in section 9, and it is why Switzerland alone cannot settle H1 or H2.
- **Diagnostic drift does not touch the outcome** — these are all-cause
  deaths — but it does affect any cause-specific secondary analysis. London's
  influenza-coded deaths went from 3 in 1888 to a fashionable label after 1890.
- **German city names are frequently illegible** in the OCR; a city whose
  identity cannot be confirmed against the page image is dropped rather than
  guessed.
- **About 10 % of arithmetic checks still fail.** Rule 4 sets the floor; cells
  in a failing block are not silently corrected.
- **The annualisation convention differs between cities** and is not
  explained; where neither convention fits (cv > 5 %), the denominator is
  treated as unrecovered and the population falls back to census
  interpolation.
- **Printers' errors exist** in the sources — one is already documented in
  [ERRATA.md](../ERRATA.md) — and a failed check is not automatically an OCR
  error.
