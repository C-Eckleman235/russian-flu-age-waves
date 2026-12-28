# Can yearly ages tell us anything?

_Exploratory, 28 December 2026. Nothing here counts towards the pre-registered tests._

Finland and Ireland print ages by year and deaths by month or quarter, but never the two crossed. Before using them we asked
whether the method works where we already know the answer.

## Idea 1: extra deaths by year and age

Compare each year's over-60s death rate with a normal year, then compare 1890 with the years after it. Baseline: the average of 1886–1889.

| Place | Real answer (monthly or weekly) | Yearly answer | Extra over-60s deaths per 10,000, 1890 / 1891 / 1892 | Normal year-to-year wobble |
|---|---|---|---|---|
| Norway | later wave worse | later worse | 4 / 28 / 66 | 17 |
| Denmark | later wave worse | later worse | 33 / 125 / 120 | 16 |
| London | later wave worse | later worse | 51 / 143 / 73 | 29 |
| Dresden | **first wave worse** | **later worse: wrong** | 9 / −50 / 40 | 28 |

- **It got the direction right in two countries and one very large city.** Changing the baseline moved Norway's 1890 figure between −15 and +21, but 1892 stayed
  well above it. So the direction holds and the ratio means nothing.
- **It fails in smaller cities.** Dresden comes out backwards, because of 1893 (+71). Munich shows fewer deaths than normal in every year.
- **It leans towards "later was worse".** The first wave is split between December 1889 and 1890, and the later figure is the worst of several years.
  We have no country where we know the answer is "no", so we can't show that the method would say so.

**Use:** whole countries only, reported as weaker evidence, and with rules frozen first. No transcription is needed: the [Human Mortality Database](https://www.mortality.org)
has yearly deaths by single year of age for Finland (from 1878), Sweden, the Netherlands, Belgium, France, Italy, Switzerland, England and Wales, Scotland and Iceland.

The pre-registered test on eight of these countries has since been run: see [RESULTS.md](RESULTS.md#yearly-ages-in-eight-countries-prereg-04-run-2026-12-28).
It used a better measure than the one above, chosen with placebo years.

## Idea 2: deaths certified as influenza, by age

Ireland's Registrar-General printed these every year from 1890. Share of influenza deaths aged 55 and over:

| Year | 1890 | 1891 | 1892 | 1893 | 1894 | 1895 |
|---|---|---|---|---|---|---|
| Influenza deaths | 1,712 | 891 | 3,742 | 1,310 | 2,032 | 1,896 |
| Aged 55 and over | **39.6%** | 52.5% | 54.1% | 54.4% | 53.2% | 53.7% |
| Aged under 10 | 26.5% | 14.6% | 17.1% | 13.5% | 17.5% | 15.1% |

The first year stands apart from all five that follow, by far more than chance (about ±2 to 3 points a year). It fits the London, Denmark and Norway pattern.

**Why it isn't proof.** This is who *doctors said* died of influenza. If they were slower to write it for old people in 1890, when the old
often died of "bronchitis", the same jump would appear. London lets us check, because its influenza labels are also split by age:

| London | 1890 | 1891 | 1892 | 1893 | 1894 | 1895 |
|---|---|---|---|---|---|---|
| Over-60s share of deaths labelled influenza | 26% | 42% | 45% | 38% | 36% | 47% |

| London wave | 1889–90 | 1891 | 1891–92 | 1893–94 | 1895 |
|---|---|---|---|---|---|
| Over-60s share of extra deaths, all causes | 32% | 51% | 44% | 23% | 58% |

The labels got the first-to-later rise right, but missed that 1893–94 fell below the first wave. So they're a useful pointer, not a measurement.

**Next for Ireland:** the same reports print deaths from every cause by age for each year, so idea 1 can be run on Ireland too. If over-60s deaths from
bronchitis and "old age" didn't jump in 1890, slow labelling is a less likely explanation.

## Files

- `data/ireland_influenza_by_age.csv`: read by eye from the scans; all six years add up to the printed totals. Source: Registrar-General for Ireland, annual
  reports for 1890–1895, table XI or XII, scanned by [NISRA](https://www.nisra.gov.uk).
- `code/yearly_calibration.py`: the checks above.
