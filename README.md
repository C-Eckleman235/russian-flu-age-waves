# Did the ages most at risk change between waves of the Russian flu?

The "Russian flu" of 1889 kept coming back for about five years. In London, the later waves
hit people over 60 far harder than the first. This project wrote down in advance what we would
expect to see if that held elsewhere, then tested it on newly transcribed records from German
cities, a published Danish series, Norway's national tables, New York City, Victoria in Australia
and 21 other cities in Europe.

**[Read the illustrated write-up](https://c-eckleman235.github.io/russian-flu-age-waves/)**,
or go straight to the [full results](RESULTS.md).

It takes up an open question from [historyproblems.com](https://historyproblems.com/p/russian-flu).

## What we found

| Prediction, written before the test | Result |
|---|---|
| Over-60s die at more than 1.5 times the first wave's excess rate in the worst later wave | Leaning yes, not confirmed: 2 of 3 places at first, 4 of 6 with Dresden, Norway and New York added |
| Infants are largely spared in the first wave and hit later | Failed: 0 of 3 places at first, 1 of 5 now, and 6 of 17 in a second set of cities |
| Over-60s make up a growing share of the excess | Not supported: up in 5 of 6, clear only in Denmark and Norway |

One pattern did hold up. After the planned tests we noticed that in the first wave infant deaths had risen less than deaths at
older ages. We wrote that down as a [new prediction](prereg/02-infant-gap-first-wave.md) and tested it on German cities we hadn't
analysed: it held in 37 of 40 (42 of 46 on fixed calendar dates). Infants weren't spared, but their deaths rose about half as much.

**Outside Europe,** [New York City](RESULTS.md#new-york-city-prereg-06-run-2026-12-29) met every prediction we could test there. Over-65s' excess was 2.7 times higher in spring 1891 than in the first wave, partly
because that wave lasted longer. We said before the test that 4 of 6 wouldn't count as confirmed, since we keep adding places.

We also transcribed twelve years of monthly deaths by age for Victoria, Australia. Our rule for spotting waves couldn't separate its first wave from a deadly summer
just before it, so Victoria [doesn't count in the table above](RESULTS.md#victoria-australia-prereg-05-run-2026-12-28). On calendar dates fixed in advance it looks like London: over-60s' excess was 3.3 times higher in 1891 than in 1890.

A blunter pre-registered check used yearly deaths in eight more countries. Deaths over 60 were higher in 1891–92 than in 1889–90 in seven of them, but usually
higher at working ages too. Only Finland showed a clear shift towards the old, so that check [didn't support the idea either](RESULTS.md#yearly-ages-in-eight-countries-prereg-04-run-2026-12-28).

**Limits.** Six places is a small test. Excess depends on the model of a normal year, and the intervals
don't cover that choice. London is where the idea came from, so it never counts as evidence for it.

## The data

| File | What it is |
|---|---|
| [`data/city_age_monthly.csv`](data/city_age_monthly.csv) | Monthly deaths by age, German cities |
| [`data/foreign_weekly.csv`](data/foreign_weekly.csv) | Weekly deaths, deaths under 1 and births: 22 cities, 1887–1896 |
| [`data/german_weekly.csv`](data/german_weekly.csv) | Weekly deaths, deaths under 1 and births: 63 German cities, 1887–1894 |
| [`data/german_weekly_keyed.csv`](data/german_weekly_keyed.csv) | Five weekly German tables read by eye |
| [`data/city_age_1890.csv`](data/city_age_1890.csv) | Ages by city, 1890 census |
| [`data/city_population.csv`](data/city_population.csv) | Yearly population and infants, worked out from printed rates and births |
| [`data/norway_monthly.csv`](data/norway_monthly.csv) | Monthly deaths by age, Norway 1886–1894: whole country, towns, countryside |
| [`data/victoria_monthly.csv`](data/victoria_monthly.csv) | Monthly deaths by age and sex, Victoria, Australia, 1884–1895 |
| [`data/victoria_population.csv`](data/victoria_population.csv) | Population, births and census age shares for Victoria |
| [`data/newyork_weekly.csv`](data/newyork_weekly.csv) | **Weekly** deaths under 1, under 5, 65 and over, and total, New York City, 1885–1895 with gaps |
| [`data/newyork_transcribed.csv`](data/newyork_transcribed.csv) | Every New York figure as printed, with finer ages and both sexes |
| [`data/newyork_population.csv`](data/newyork_population.csv) | New York's census counts and age shares |
| [`data/ireland_influenza_by_age.csv`](data/ireland_influenza_by_age.csv) | Deaths certified as influenza by age, Ireland, yearly 1890–1895 |
| [`ocr_harness/runs/`](ocr_harness/runs) | The raw text-recognition output, over 1,000 page files |

The city tables come from the *Veröffentlichungen des Kaiserlichen Gesundheitsamtes*. The journal prints totals
and death rates beside its figures, and every row was checked against them. Rows that fail are
flagged or left out. Some errors will remain: check the scan (page numbers are in every row) before leaning on
a single cell. Mistakes in the originals are listed in [ERRATA.md](ERRATA.md).

## Where not to look

These can't answer the question as far as we could find, so you can skip them or start from what's missing.

| Place | What's missing |
|---|---|
| Italy, Finland, Ireland | The yearly volumes we sampled don't cross age with month. Yearly ages can still hint at an answer: see [YEARLY_DATA.md](YEARLY_DATA.md) |
| Vienna | The 1893 city yearbook gives ages for the whole year only |
| Hamburg, Breslau, Elberfeld | Ages by month exist, but our rule finds no first wave to compare with (Elberfeld: no waves) |
| Nuremberg | No printed table of its 1890 deaths by age |

[SOURCE_TRIAGE.md](SOURCE_TRIAGE.md) has the volumes and links.

**Worth trying next:** [SwedPop](https://swedpop.se) offers individual records of deaths in Sweden, 1830–2024, free after registration. We haven't used it yet.
New York's report for 1893 would fill the one gap in its later waves; we couldn't find it.

## Pre-registration

The protocol was fixed on 18 December 2026, before any excess deaths by age were computed for the test populations.

- [The protocol](prereg/01-age-shift-across-waves.md), never edited since
- [Every deviation](prereg/deviations.md), with what we had already seen when we made it
- [How to check the timestamp yourself](prereg/README.md)

## Run it

Python 3.12 or later.

```
pip install -r requirements.txt
python infant_extension.py                    # the 21 foreign cities
python infant_extension.py --windows fixed    # the same on calendar dates
python infant_exploratory.py                  # infants against everyone older (unplanned)
python infant_gap.py                          # infants against everyone older, German cities
python added_cities.py                        # the main test for Dresden and Elberfeld
python norway.py                              # the main test for Norway
python victoria.py                            # the main test for Victoria (also --windows fixed, --windows text)
python code/victoria_build.py                 # recheck Victoria's printed totals
python newyork.py                             # the main test for New York (also --windows fixed, --registered-only)
python ocr_harness/newyork_series.py          # recheck New York's printed sums and rebuild its weekly table
python yearly_test.py                         # yearly ages, eight countries
python code/norway_build.py                   # recheck Norway's printed totals
python ocr_harness/foreign_series.py          # rebuild foreign_weekly.csv from the page text
python ocr_harness/keyed_weekly.py            # recheck the pages read by eye
```

`confirmatory.py` runs the main tests. It also needs two files we can't redistribute, for Denmark, and `norway.py` and `yearly_test.py` need Human Mortality Database files: see
[DATA_SOURCES.md](DATA_SOURCES.md) for where they come from and where to put them.

## Working notes

Written along the way and kept as they were, so parts are out of date. `RESULTS.md` wins wherever they disagree.

- Sources: [SOURCE_TRIAGE.md](SOURCE_TRIAGE.md), [MONOGRAPHS_FOUND.md](MONOGRAPHS_FOUND.md), [VALLERON_FINDINGS.md](VALLERON_FINDINGS.md), [KGA_AGE_TABLE_INDEX.md](KGA_AGE_TABLE_INDEX.md)
- Method: [METHOD_PLAN.md](METHOD_PLAN.md), [METHODOLOGY.md](METHODOLOGY.md), [HANLON_FIRST_LOOK.md](HANLON_FIRST_LOOK.md)
- Reading the tables: [OCR_RESULTS.md](OCR_RESULTS.md), [ocr_harness/](ocr_harness/README.md)

## Reuse

- **Code:** [MIT](LICENSE).
- **Our tables, results and writing:** [CC BY 4.0](LICENSE-DATA).
- **Raw machine-read page text** (`ocr_harness/runs/`): [CC BY-NC 4.0](ocr_harness/runs/LICENSE.md), non-commercial use only, because the library that made the scans asks for that.
- **Not ours to license:** the scan of the Hamburg table in the write-up (`writeup/hamburg_1890.jpg`), which the Bayerische Staatsbibliothek marks
  [no copyright, non-commercial use only](https://rightsstatements.org/vocab/NoC-NC/1.0/).

[Terms at a glance](DATA_SOURCES.md#terms-at-a-glance) lists every source, its terms and what we share from it.

Please also credit the [original sources](DATA_SOURCES.md).

## Who made this

A hobby project by Connor Eickelman, working with Claude (Anthropic), which found sources, wrote the code, read
scans and drafted the text. It hasn't been peer reviewed. Corrections are very welcome: open an issue.
