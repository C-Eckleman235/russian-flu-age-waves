# Prereg 03: does Norway show the London pattern among over-60s?

**Data covered:** deaths by month and birth year in Norway, 1886–1894, from nine yearly volumes of *Tabeller vedkommende
Folkemængdens Bevægelse* (Norges officielle Statistik, third series, nos. 100, 110, 131, 155, 167, 211, 234, 280, 302).
**In short:** the rules of [prereg 01](01-age-shift-across-waves.md), applied to one more population. Only the differences
are written out here.

## 1. What we had seen when this was written

- All results so far for London, the German and foreign cities, Dresden, Elberfeld and Denmark.
- Norwegian numbers: the whole 1891 table, the 1886–90 table with its five years added together, and the all-age totals
  for each month of 1886–90. The 1891 table shows high deaths at 60 and over in April and May. The all-age totals are highest in January 1890.
- For the other years: only the row labels. **No 1889 or 1890 deaths by age and month, no expected deaths, no excess, no wave dates.**
- We have not looked up what others found for Norway.

## 2. Predictions

- **H1:** the over-60s' excess death rate in the worst later wave is more than 1.5 times the rate in the first wave.
- **H3:** over-60s make up a larger share of the excess after the first wave than in it.

H2 (infants) can't be tested, because babies are inside the 0–4 group. H4 used ages 20–40, which this source doesn't have, so
15–29 and 30–59 are reported without a verdict. H5 is reported.

## 3. What a result would mean

One country can't settle this. Counting Dresden (deviation D9), H1 is met in 2 of 4 places and H3 in 3 of 4. Norway makes H1 either 3
of 5 or 2 of 5. **Both are below two thirds, so H1 stays unconfirmed whatever happens here.** Norway tells us which way the evidence leans.
H3 is judged by section 9 of prereg 01, which also asks whether each rise is clear of its interval.

## 4. Differences from prereg 01

1. **Age groups** are the source's own: 0–4, 5–14, 15–29, 30–59, 60 and over. They are year of death minus year of birth, so
   "60 and over" includes people who would have turned 60 later that year.
2. **Denominators** are Human Mortality Database exposures (country code NOR), matched to those groups by taking half of
   each boundary age: the oldest group is all exposure at 60 and over plus half of that at 59. Yearly values sit at mid-year and are interpolated,
   as for Denmark.
3. **The whole country is the counted population.** Towns and countryside are run the same way for H3 only, since it needs no
   population by age, and are not counted. Their all-age offset is the country's.
4. **1895 is missing**, so the last calendar window is dropped.
5. Deaths with no month are left out. Deaths with no birth year count in the all-age total only.
6. The 1891 volume labels its oldest group "1830 and earlier" where the pattern needs 1831. We treat this as a misprint.

Everything else is unchanged: model, wave rule for monthly data, margins, 1,000 bootstrap draws, seed, and the calendar windows
as the sensitivity check. The code is `norway.py`, which calls `confirmatory.py`.

## 5. Transcription and checks

The nine tables are read by eye into `data/norway_monthly.csv`. Each must pass its printed row and column totals, and country must equal towns plus
countryside. The 1886–90 volume (no. 276, table 23) prints the five-year sum of every cell as a further check. A cell that fails is
re-read from the scan. If the page itself doesn't add up, the printed cell is kept and listed. At least 90% of checks must pass.

## 6. Reporting

The result goes into RESULTS.md and the write-up whichever way it falls.
