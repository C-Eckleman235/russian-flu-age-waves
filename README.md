# Did the ages most at risk change between waves of the Russian flu?

The "Russian flu" of 1889 kept coming back for about five years. In London, the later waves
hit people over 60 far harder than the first. This project wrote down in advance what we would
expect to see if that held elsewhere, then tested it on newly transcribed records from German
cities, a published Danish series and 21 other cities in Europe.

**[Read the illustrated write-up](writeup/index.html)** (download the file and open it in a browser),
or go straight to the [full results](RESULTS.md).

It takes up an open question from [historyproblems.com](https://historyproblems.com/p/russian-flu).

## What we found

| Prediction, written before the test | Result |
|---|---|
| Over-60s die at more than 1.5 times the first wave's excess rate in the worst later wave | Threshold met in 2 of 3 places, but fragile: it fails without Denmark, or with fixed calendar dates |
| Infants are largely spared in the first wave and hit later | Failed: 0 of 3 places, then 6 of 17 in a second set of cities |
| Over-60s make up a growing share of the excess | Not supported: up in all 3, clear only in Denmark |

One lead, noticed only after the planned tests: in the first wave, infant deaths rose by a median
23% and deaths at age 1 and over by 50%, across 17 cities. In later waves the two were about equal. It
needs testing on data we haven't seen.

**Limits.** Three places is a small test. Excess depends on the model of a normal year, and the intervals
don't cover that choice. London is where the idea came from, so it never counts as evidence for it.

## The data

| File | What it is |
|---|---|
| [`data/city_age_monthly.csv`](data/city_age_monthly.csv) | Monthly deaths by age, German cities |
| [`data/foreign_weekly.csv`](data/foreign_weekly.csv) | Weekly deaths, deaths under 1 and births: 22 cities, 1887–1896 |
| [`data/german_weekly_keyed.csv`](data/german_weekly_keyed.csv) | Five weekly German tables read by eye |
| [`data/city_age_1890.csv`](data/city_age_1890.csv) | Ages by city, 1890 census |
| [`data/city_population.csv`](data/city_population.csv) | Yearly population and infants, worked out from printed rates and births |
| [`ocr_harness/runs/`](ocr_harness/runs) | The raw text-recognition output, over 1,000 page files |

The city tables come from the *Veröffentlichungen des Kaiserlichen Gesundheitsamtes*. The journal prints totals
and death rates beside its figures, and every row was checked against them. Rows that fail are
flagged or left out. Some errors will remain: check the scan (page numbers are in every row) before leaning on
a single cell. Mistakes in the originals are listed in [ERRATA.md](ERRATA.md).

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
python ocr_harness/foreign_series.py          # rebuild foreign_weekly.csv from the page text
python ocr_harness/keyed_weekly.py            # recheck the pages read by eye
```

`confirmatory.py` runs the main tests. It also needs two files we can't redistribute, for Denmark: see
[DATA_SOURCES.md](DATA_SOURCES.md) for where they come from and where to put them.

## Working notes

Written along the way and kept as they were, so parts are out of date. `RESULTS.md` wins wherever they disagree.

- Sources: [SOURCE_TRIAGE.md](SOURCE_TRIAGE.md), [MONOGRAPHS_FOUND.md](MONOGRAPHS_FOUND.md), [VALLERON_FINDINGS.md](VALLERON_FINDINGS.md), [KGA_AGE_TABLE_INDEX.md](KGA_AGE_TABLE_INDEX.md)
- Method: [METHOD_PLAN.md](METHOD_PLAN.md), [METHODOLOGY.md](METHODOLOGY.md), [HANLON_FIRST_LOOK.md](HANLON_FIRST_LOOK.md)
- Reading the tables: [OCR_RESULTS.md](OCR_RESULTS.md), [ocr_harness/](ocr_harness/README.md)

## Reuse

- **Code:** [MIT](LICENSE).
- **Our transcriptions, results and writing:** [CC BY 4.0](LICENSE-DATA).
- **Not covered:** the scan of the Hamburg table in the write-up (`writeup/hamburg_1890.jpg`) belongs with the
  Bayerische Staatsbibliothek's scans, marked [no copyright, non-commercial use only](https://rightsstatements.org/vocab/NoC-NC/1.0/).
  The library puts that mark on the volumes we transcribed from too, so check its terms before any commercial use.

Please also credit the [original sources](DATA_SOURCES.md).

## Who made this

A hobby project by Connor Eickelman, working with Claude (Anthropic), which found sources, wrote the code, read
scans and drafted the text. It hasn't been peer reviewed. Corrections are very welcome: open an issue.
