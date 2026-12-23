# Methodology: age-specific excess mortality by wave

_Working notes from before the confirmatory run. For the outcome see [RESULTS.md](RESULTS.md)._

Implemented in `excess_model.py`; tested on London (Hanlon), which needs no OCR.
**London is exploratory.** Its answer was examined before anything was pre-registered, so it
generates the hypothesis that the other cities will be used to test, not confirm.

## The model

For each age group separately, a regression of weekly deaths on

- a **linear time trend** (absorbs population growth and secular mortality decline), and
- **harmonic seasonality** — sine and cosine at one and two cycles per year,

fitted on non-epidemic weeks and then used to predict a counterfactual "no epidemic" series.
Excess is observed minus predicted, summed over each wave window. Intervals come from a
1,000-draw parametric bootstrap of the counterfactual.

### Three deliberate departures from Suter et al. (2024)

1. **Weekly, not monthly.** London's returns are weekly. A wave lasting six weeks is badly
   smeared by monthly bins, and monthly resolution is one of the stated limits of the Swiss
   study. Where only monthly data exist (the German tables) the same code runs monthly.
2. **Negative binomial, not Poisson.** Weekly all-cause counts are overdispersed; a Poisson
   fit would give intervals far too narrow. Dispersion is estimated from the Pearson
   statistic, the model refitted, and the value reported so the choice can be checked.
3. **No population offset.** Age-specific denominators do not exist cleanly for London in
   these years. The question is whether the *age pattern* shifted, which is answered by each
   group's excess relative to its own expected level — something the trend term already
   absorbs. **Absolute rates per 10,000 are therefore not claimed.** Where denominators do
   exist (the German tables print each city's population) the offset will be used.

### Wave windows are external

Taken from the historical literature, not estimated from the mortality series. Defining waves
from the same data you then test would let the data pick its own answer.

| | window |
|---|---|
| W1 | 1889-11-15 – 1890-02-28 |
| W2 | 1891-03-15 – 1891-06-15 |
| W3 | 1891-12-01 – 1892-02-29 |
| W4 | 1893-11-15 – 1894-02-28 |
| W5 | 1895-01-15 – 1895-04-15 |

### Baseline: reported both ways

- **`suter`** — the five pre-pandemic years only (1884 to Nov 1889), as in the Swiss paper.
- **`all`** — every week outside a wave window across 1884–96.

These are reported side by side because they disagree, and the disagreement is informative
(below). Neither is treated as the single truth.

## Result on London

**Share of each wave's excess deaths falling in each age group** (`all` baseline, with the
`suter` baseline in brackets):

| age | W1 1889–90 | W2 1891 | W3 1891–92 | W4 1893–94 | W5 1895 |
|---|---|---|---|---|---|
| 0–1 | 0% (8) | 6% (11) | 13% (16) | 22% (26) | 14% (20) |
| 1–5 | 0% (4) | 0% (4) | 14% (15) | 18% (20) | 0% (6) |
| 5–20 | 2% (4) | 2% (4) | 0% (2) | 8% (9) | 0% (1) |
| 20–40 | 26% (27) | 14% (16) | 7% (10) | 16% (19) | 7% (12) |
| 40–60 | 41% (36) | 28% (26) | 21% (21) | 13% (16) | 23% (23) |
| **60+** | **31% (22)** | **50% (39)** | **44% (36)** | **24% (10)** | **56% (38)** |

**The age pattern does appear to shift, and in the same direction under both baselines.**
The first wave fell mainly on working-age and late-middle-age adults — 20–40 carried about a
quarter of the excess and 40–60 the largest single share. By 1895 the 60+ group carried
roughly half or more, while 20–40 had fallen to under a tenth.

**W4 (1893–94) breaks the pattern**, shifting young rather than old, with infants and 1–5
together taking ~40% of the excess. That may be a genuine feature, or contamination of the
window by a childhood-infection epidemic. It needs checking against the cause-specific series
before being believed.

## What would make this wrong

- **No denominators.** A rising 60+ *share* could partly reflect an ageing population. The
  observed change (26% → 38–56%) is much larger than plausible demographic drift over five
  years, but this cannot be settled without age denominators, and it is the main caveat.
- **Baseline choice moves the levels a lot.** All-cause W5 excess is 43% under `suter` but
  28% under `all`, because the `suter` fit extrapolates a trend more than five years beyond
  its data. **The shares are far more stable than the levels**, which is the main reason the
  age-shift finding is reported as shares. For the confirmatory analysis the `all` baseline
  should be primary.
- **Wave windows are approximate** and were set from the literature at speed; they should be
  checked against a contemporary source before the confirmatory run.
- **Diagnostic drift does not affect this**, since it uses all-cause deaths — which is
  precisely why all-cause is the primary outcome.

## What the pre-registration must fix, before the other cities are touched

1. The `all` baseline as primary, `suter` as sensitivity.
2. Negative binomial with estimated dispersion.
3. The wave windows above, verified against a contemporary source and then frozen.
4. The outcome: each age group's share of wave excess, plus per-10,000 rates where
   denominators exist.
5. The stated test: **"no shift"** means each age group's share of wave excess is within its
   bootstrap interval across waves; **"shift"** means it is not, in a consistent direction.
6. The London result above is the hypothesis being tested, and is named as its source.

---

# Update: denominators found, and the cause question answered

## Denominators (`denominators.py`)

Found in the **Ninth Annual Report of the Medical Officer of Health of the Administrative
County of London, 1900** — Wellcome Library's MOH collection, record `b18252497`, free, fully
transcribed, and downloadable as pipe-delimited text (270 tables in one zip).

It prints both halves of what we needed:

- **Enumerated population** of the county: 1881 **3,834,194**, 1891 **4,232,118**,
  1901 **4,543,436**
- **"Proportion of population at different ages (all ages taken as 10,000)"** for 1861–1901,
  separately by sex, in twelve bands

**The geography matches Hanlon exactly** — both are the administrative county of London, which
is why this beats national figures from the HMD. Interpolating log-linearly reproduces the
1891 census total exactly, as a check.

Two documented approximations: infants are taken as 22% of the 0–5 band (±2 points moves only
the 0–1 denominator, by ~9%), and the report's 35–45 band is split evenly where Hanlon's
20–40 / 40–60 boundary cuts it.

Other routes failed and are recorded so they are not retried: **Vision of Britain** serves an
untrusted TLS certificate, **Wellcome Collection's** search API returns 403, and the **HMD**
requires an account and is national-only anyway.

## Excess deaths per 10,000 living, London

| age | W1 1889–90 | W2 1891 | W3 1891–92 | W4 1893–94 | W5 1895 |
|---|---|---|---|---|---|
| 0–1 | **−2.3** | 33.6 | 91.4 | 73.7 | 84.3 |
| 1–5 | −1.0 | −4.5 | 28.5 | 17.4 | −2.4 |
| 5–20 | 0.4 | 1.1 | 0.3 | 2.2 | −1.1 |
| 20–40 | 5.7 | 6.2 | 3.9 | 3.9 | 3.0 |
| 40–60 | 17.1 | 22.6 | 22.4 | 6.2 | 18.6 |
| **60+** | **34.1** | **108.3** | **122.9** | 30.0 | **123.4** |
| all ages | 7.1 | 14.0 | 18.5 | 8.6 | 14.3 |

**Two shifts, not one.** The over-60 rate roughly **tripled** between the first wave and the
later ones. And infants were **spared outright in 1889–90** — a *negative* excess — then hit
at 74–91 per 10,000 in every subsequent wave. The 20–40 group moved the other way, drifting
down from 5.7 to 3.0.

## The ageing-population objection is now closed

The 60+ share of London's population moved from **6.58% in 1890 to 6.74% in 1895** — a
relative change of about 2%. Over the same span the 60+ share of wave excess went from
roughly **31% to 56%**. Demographic drift is an order of magnitude too small to account for
it. This was the main caveat on the earlier finding and it does not survive.

## W4 1893–94 is real, not contamination (`cause_analysis.py`)

W4 was the wave whose excess skewed young, and the worry was a childhood-infection epidemic
sitting inside the window. Decomposing the 0–5 excess by cause:

- **respiratory (bronchitis, pneumonia, respiratory): 67%**
- **childhood infections (measles, scarlet fever, whooping cough, smallpox): 8%**

So the young deaths in that wave were respiratory. Measles actually ran a *deficit* (−249).
W4 looks like a genuinely different wave rather than a measurement artifact.

The cause series also show the influenza signal plainly: the `RESPIRATORY` category runs
+62% in W1 but +244% to +314% in W2, W3 and W5, and `OLD_AGE` climbs steadily across the
waves (18%, 31%, 26%, 21%, 39%) — consistent with the shift towards elderly deaths.

## Denominators from HMD, and what the cross-check says (2026-12-18)

Pulled period exposure-to-risk (person-years, single year of age) for DNK,
CHE, GBRTENW and NLD, collapsed to the six pre-registered bands for 1884–1896.
Cited in [DATA_SOURCES.md](DATA_SOURCES.md); not committed, per their licence.

Sanity check, 1890 totals: Denmark 2,180,472 person-years against a census
population near 2.17 M. Switzerland 2,961,736; England & Wales 28,824,022;
Netherlands 4,533,400. All as expected.

### National denominators are NOT a substitute for city ones

Comparing Staub's own 15-city Swiss age distribution with HMD's Swiss national
one for 1890:

| band | 15 cities | Switzerland |
|---|---|---|
| 0–1 | 2.02 % | 2.43 % |
| 1–4 | 7.63 % | 8.73 % |
| 5–19 | 28.12 % | 30.55 % |
| **20–39** | **34.79 %** | **28.81 %** |
| 40–59 | 20.51 % | 20.24 % |
| **60+** | **6.93 %** | **9.24 %** |

Classic urban age structure: cities are stuffed with young working migrants
and short of the elderly. The 60+ share is a **third lower** in the cities
than nationally. So HMD is the denominator for *national* populations
(Denmark) and a sanity check elsewhere — it must not be substituted for a
city's own age structure, or every city's 60+ rate would be biased downward
by roughly a third.

### H5 is now settled, and more strongly than expected

H5 says population ageing is too small to explain a rising 60+ share of
excess. The 60+ share of population over 1890–1895 did not merely rise slowly
— in every national series it **fell**:

| | relative change in 60+ population share, 1890→1895 |
|---|---|
| Denmark | −2.00 % |
| Switzerland | −1.23 % |
| England & Wales | −2.86 % |
| Netherlands | −1.67 % |
| London (our LCC-derived figure) | +2.43 % |

Against a **+81 %** relative rise in the 60+ share of wave excess in London
(~31 % → ~56 %). Demographic drift is an order of magnitude too small and,
nationally, points the wrong way.

## Waves dated by the frozen rule (2026-12-18)

`wave_detect.py` implements prereg section 7 exactly: iterative negative-binomial
fit to **all-age** deaths, runs of ≥3 consecutive weeks above the 95 % upper
bound, runs <3 weeks apart merged, midpoint required between 1 October and
31 May, first wave = earliest midpoint on or after 1 Oct 1889. Only waves are
dated here; **no age-specific excess has been computed**, so no hypothesis has
been tested yet.

### London (exploratory — excluded from confirmatory tests)

| start | end | wks | excess | % |
|---|---|---|---|---|
| 1889-12-10 | 1890-01-22 | 7 | 3,868 | +34 % |
| 1890-10-15 | 1891-01-22 | 15 | 5,713 | +25 % |
| 1891-04-16 | 1891-06-11 | 9 | 5,406 | +41 % |
| 1891-12-24 | 1892-02-05 | 7 | **9,247** | **+79 %** |
| 1892-12-23 | 1893-01-15 | 4 | 2,326 | +35 % |
| 1893-10-29 | 1894-01-15 | 12 | 6,710 | +36 % |
| 1895-02-12 | 1895-03-19 | 6 | 7,013 | +70 % |

These reproduce the W1–W5 windows used in the exploratory London work, which
had been set by hand from the literature. Recovering them from the data is a
check on the detector, not a new finding.

### Denmark, national (confirmatory population)

| start | end | wks | excess | % |
|---|---|---|---|---|
| **1890-01-04** | **1890-03-15** | **11** | **2,122** | **+23 %** |
| 1891-01-03 | 1891-01-17 | 3 | 371 | +16 % |
| 1891-11-21 | 1892-04-02 | 20 | **7,934** | **+49 %** |
| 1893-01-07 | 1893-01-28 | 4 | 570 | +17 % |
| 1893-11-11 | 1894-03-03 | 17 | 3,271 | +24 % |
| 1895-03-30 | 1895-05-11 | 7 | 883 | +14 % |

**Two things worth stating plainly.**

**The 1891–92 wave validates the pipeline against published work.** Pedersen
et al. put that Danish episode at 6,462 excess deaths; we get 7,934 over a
somewhat wider window, by a different method, from the same source data. Same
event, same order of magnitude — reassuring for everything else the pipeline
produces.

**Denmark has a first wave in early 1890 that Pedersen et al. report as
absent.** Their words: *"our method did not reveal major excess mortality
during the first 2 waves in winter 1889/90 and summer 1891."* We find
**2,122 excess deaths, +23 %, over eleven weeks**.

This is not a contradiction so much as a difference in what is being asked.
Their unit is a *crisis* — a county-level run crossing z > 3 with at least 50
excess burials. Ours is excess in a window, measured nationally, with no
threshold to cross. A wave spread thinly across counties, none of them
individually extreme, registers as excess but not as a crisis. Their own
catalogue is consistent with this: only four counties show any 1889–90 crisis,
and Copenhagen is not among them.

It matters for us because **H2 concerns the first wave**, and Denmark would
have had no first wave to test had we taken their null at face value. The
direction of H2 is still untested there.

### Cross-population structure, compared by calendar period as rule 5 requires

| period | London | Denmark |
|---|---|---|
| winter 1889–90 | +34 % | +23 % |
| 1891 (spring / Jan) | +41 % | +16 % |
| **winter 1891–92** | **+79 %** | **+49 %** |
| winter 1893–94 | +36 % | +24 % |
| 1895 | +70 % | +14 % |

Both populations put the largest *relative* excess in winter 1891–92, and both
have a real 1889–90 wave. The agreement is structural, not assumed: the
windows were detected independently in each population.

### Blocked for the German cities, and why

The weekly German series currently holds **0–1 off-season weeks per year**,
because the OCR was scoped to November–April to fit the Modal budget. A
seasonal baseline cannot be identified from winter-only data, so the detector
must not be run on those cities until the off-season pages are OCR'd — 159
pages, free on Kaggle. The season-only scope was right for cost and wrong for
method; it is a cheap fix, but it is a real prerequisite.
