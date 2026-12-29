# Errata found in the sources

Printed errors in the originals, found by the OCR harness's totals checks. These matter
because a failed check is **not** automatically an OCR error — some fraction are the
compositor's. Recording them keeps us from "fixing" our pipeline to match a wrong number.

---

## KGA *Veröffentlichungen* vol. 15,a (1891), printed p. 276 — Berlin, September 1890

**The "10 bis 15 Jahre" cell for September reads 23. It should be 33.**

How we know:
- September's twelve age columns sum to 2,578, but the printed row total is 2,588.
- The annual "10 bis 15" column sums to 342 across the twelve months, but the printed
  annual figure is 352.
- Both discrepancies are exactly 10, and they intersect at one cell.
- Every one of the other eighteen columns reconciles exactly, and the printed annual row's
  age columns sum exactly to the printed annual death total (33,393).

So the row total and the column total were both computed from 33; only the cell itself is
wrong. Checked at 8× magnification: the page really does print 23, and the typeface
distinguishes 2 from 3 unambiguously (the 38 directly below it is plain). This is a
typesetting error in the 1891 original, not an artefact of the scan or of our reading.

**Handling:** keep the printed value in the raw transcription, and apply the correction in
a separate, logged step. Never silently overwrite.

---

## Not an erratum: the monthly death rates

The monthly "auf 1000 Einw. und auf's Jahr berechnet" column does **not** reconcile against
the single population printed in the left margin. That is by design, not error. Inverting
the printed rates for Berlin 1890 recovers a population that climbs monotonically through
the year:

| | implied population |
|---|---|
| January | 1,531,657 |
| April | 1,540,813 |
| July | 1,552,989 |
| October | 1,566,002 |
| December | 1,579,983 |
| **printed (annual)** | **1,552,302** |

The compilers annualised each month against a month-specific interpolated population, and
the printed figure is the mid-year value — it falls neatly between July and August.

**This is a gift.** It means we can recover a *monthly* population series for every city in
the series directly from the printed rates, rather than interpolating between censuses ten
years apart. Better denominators than Suter et al. had, from the same page as the numerator.

---

## The annualisation convention is not constant across cities

Inverting the printed rate column recovers each month's denominator, but only
if you annualise the way the compiler did. Two conventions appear:

- **day-weighted** — `rate = deaths / pop × 1000 × 365 / days_in_month`
- **uniform** — `rate = deaths / pop × 12000`, every month a twelfth of a year

They differ by 365/(12 × days): −1.9 % for a 31-day month, +1.3 % for a 30-day
one, +8.6 % for February. That sawtooth is diagnostic, and it is large next to
the ~0.1 % scatter of the right convention, so the choice can be made per block
from the data.

### It is not simply a per-city habit

Clustering blocks by recovered population to follow a city across volumes:

| city (approx. pop) | convention by data year |
|---|---|
| Hamburg (~577k) | 1888 unif, 1890 unif, 1891 unif |
| Aachen (~103k) | 1888 unif, 1888 unif, 1889 unif |
| Wien (~790k) | 1885 unif, 1887 unif |
| Berlin (~1.70M) | 1890 days, 1891 days, 1892 amb, 1894 days, 1895 days |
| Breslau (~338k) | 1886 days, 1888 days, 1889 days, **1890 unif**, 1891 days |
| (~280k) | 1886 unif, 1887 days, 1887 unif, 1888 unif, 1889 days, 1890 days |

Some cities are perfectly consistent; others flip between years, and one
appears both ways within a single year. The population clustering is crude
(Berlin splits across two clusters, and several blocks have no readable city
name at all), so the inconsistency may be partly an artefact of mislabelling —
but it is not a clean per-city rule.

### What we can and cannot say

**Established:** the two conventions exist and the discrimination is real
(cv 0.02 % against 2.84 % on the same block is not noise), and the recovered
denominators check out against the margins that OCR'd cleanly to within 0.04 %.

**Hypothesis, unverified:** the *Reichsgesundheitsamt* aggregated returns
computed by each city's own statistical office, and reprinted them. "Auf's
Jahr berechnet" admits both readings, and ×12 is far easier with a slide rule.
Municipal statistical practice in this period was actively being standardised,
which implies it was not yet standard.

**Searched and not found:** none of the 477 weekly pages or 29 monthly pages
states the formula. Only four passages mention "auf's Jahr" at all and none
gives a divisor. The volumes' introductory matter has not been checked, and
that is where a *Vorbemerkung* would sit.

Practically this does not matter: the model is chosen per block by the data,
and a block where neither fits (Nürnberg 1891, cv 2.2 % and 3.3 %) is flagged
rather than silently given a wrong denominator.

---

## Misprints found while building the monthly city series (2026-12-22)

Each was found because a row total and a column total disagree by the same amount.
The corrected values live in `ocr_harness/monthly_series.py` and
`ocr_harness/monthly_corrections.json`; the raw OCR is untouched. For the monthly cells we
have not established whether the fault is the compositor's or a reading/scan fault.

| City, period | Column | Read as | Should be |
|---|---|---|---|
| Berlin, Jan 1889 | 0–1 legitimate | 353 | 653 |
| Berlin, Jan 1892 | 0–1 legitimate | 262 | 662 |
| Aachen, Jan 1888 | 0–1 | 36 | 46 |
| Vienna, Apr 1894 | 10–15 | 148 | 48 |
| Breslau, year 1887 | 0–1 illegitimate | 761 | 766 |
| Breslau, year 1888 | 0–1 illegitimate | 769 | 759 |
| Dresden, year 1889 | 0–1 legitimate | 1516 | 1560 |

Breslau 1891 is different: the page prints deaths from the preliminary return (9,878) beside
ages from the final one (9,909), so 11 of its 12 months do not add up. The ages are used.

## Norway

The 1891 volume (no. 211, table 13) labels its oldest group "1830 og tidligere", where the sequence of the other years requires 1831.
Read as a misprint; no figures are affected.

## New York City

Cells where the scan is clear but the page doesn't agree with itself. We keep what is printed.

| Week ending | Printed | What the sums need |
|---|---|---|
| 6 Jun 1885 | 31 deaths at 35–40 | 30 by cause |
| 5 Sep 1885 | 0 at 10–15 | 9 |
| 10 Apr 1886 | 43 at 55–60 | 33 |
| 1 May 1886 | 33 at 3–4 | 23 |
| 26 Jun 1886 | 26 at 5–10, 10 at 10–15 | 27 and 9 by cause |
| 14 Aug 1886 | 412 males | 404 by cause |
| 28 Aug 1886 | 18 zymotic deaths at 3–4 | 8 |
| 6 Nov 1886 | 39 at 45–50 | 29 |
| 27 Aug 1887 | 11 at 4–5 | 9 by cause |
| 17 Dec 1887 | 42 at 45–50 | 43 by cause |
| 3 Mar 1888 | 47 at 70 and over | 45 (**used in the test as printed**) |
| 20 Oct 1888 | 249 under five | 247, as later issues print (247 used) |
| 13 Apr 1889 | ages add to 863 | 861 |
| 1 Jun 1889 | 229 females | 299 |
| 1895 | 4,601 deaths at 65 and over in the year | weeks add to 4,602 |

- Reprints of the weeks ending 19 October and 2 November 1889 give 183 and 140 deaths at "one month to one year". Those are everyone from one month to five years. The weeks' own tables have 99 and 79.
- The week ending 11 January 1890 has 61 deaths under one month and 328 under five in the *City Record*, 60 and 327 in the yearly report.
