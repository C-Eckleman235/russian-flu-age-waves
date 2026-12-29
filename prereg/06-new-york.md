# Prereg 06: does New York City show the London pattern?

**Data covered:** deaths by week and age in New York City (as it was before the 1898 merger), 1885–1895, from *The City Record* and the
yearly reports of the Board of Health.
**In short:** the rules of [prereg 01](01-age-shift-across-waves.md) applied to one more place. Only the differences are written out here.

## 1. What we had seen when this was written

This is the least blind of our tests, because we had to read tables to find out what they contain.

- All our results so far, for every other place.
- **First wave:** the week ending 4 January 1890 in full (1,202 deaths, 134 of them at 65 and over), and infants, under-fives and over-65s for the seven weeks
  before it. So we know deaths at 65 and over jumped that week.
- **Later waves:** weekly ages for January to mid-March of 1891 and 1892 and about January to March of 1894; monthly ages for May to December 1891 and January to May 1892.
- **Ordinary weeks:** July to September 1889, the week ending 12 January 1889, and single weeks of 1886, 1887 and 1888.
- **Thumbnails of the yearly reports' weekly tables for 1889–1892**, seen while finding where the rows are. Some figures could be made out, including deaths at 65 and
  over in early 1890, which were high in January and falling by February. They were not written down or used.
- Yearly deaths by age, 1890–1894.
- **No expected deaths, excess or wave dates have been worked out.** We have not looked up what others found for New York.

## 2. Predictions

H1, H2 and H3 as in prereg 01, with **65 and over in place of 60 and over**, because the source can't be cut at 60. H4 (ages 20–40) can't be tested: weekly tables
after June 1890 don't separate working ages. H5 is reported.

## 3. What a result would mean

Before this test H1 is met in 3 of 5 places, H2 in 0 of 4 and H3 in 4 of 5. New York makes H1 either 4 of 6 or 3 of 6. **As in prereg 05, 4 of 6 will not be called
"confirmed"**, because we keep adding places and looking at the count. H2 can't reach two thirds whatever happens here.

## 4. Differences from prereg 01

1. **Ages:** under 1, 1–4, 5–64, 65 and over. 5–64 is the total minus the rest.
2. **Which source is used for which week.** *City Record* to 22 March 1890, Board of Health reports after that (1890–1892, 1894 and 1895). Where both give a week, the *City Record* is used and
   disagreements are listed.
3. **Two ways of counting.** Until 10 March 1888 the tables count deaths that happened in the week. From 4 August 1888 they count deaths registered in it. Both are used as printed.
   *Check:* the test is run again without the earlier tables (`--registered-only`).
4. **Gaps.** 162 weeks before December 1889 have ages, 3.10 years' worth, which meets rule 2 of prereg 01. They are not continuous: 1885–1887 are spring to autumn only.
   Missing weeks are left out, never filled in, and break a run of high weeks.
5. **1893 is missing** unless its report turns up before transcription ends. A calendar window counts only if at least 75% of its weeks are there. A wave
   that touches a gap is kept and marked as cut short.
6. **Population.** Total: federal census of 1880 and the city's police censuses of October 1890 and April 1895, growing at a steady rate between them. The federal count of 1890 was
   11% lower than the police one four months later, and the Board of Health judged the police counts right. Shares by age: federal census of June 1890 and
   police census of April 1895, interpolated, and held flat before and after.
7. **Infants** are divided by the census count under 1, not births, because New York's births were badly under-registered.

Model, wave rule, margins, calendar windows, 1,000 bootstrap draws and seed are unchanged. The code is `newyork.py`, which calls `confirmatory.py`.
It has been tried on made-up numbers with the real record's gaps (`--simulate`), and it finds the changes planted in them.

## 5. Transcription and checks

Strips cut from the scans (`ocr_harness/city_record_crops.py`, `health_report_crops.py`) are read by text recognition on Kaggle (PaddleOCR-VL). That was started before this file was frozen,
but **its output has not been opened.** A figure is accepted only if it passes a printed sum or matches a reprint. Everything else is read by eye from the scan.

In the *City Record*, ages must add up to the total and under-five ages to the printed "total under 5". Until March 1888, five groups of causes must also add up to the total at every age.
From August 1888 each week's figures are reprinted in the next seven issues, which must agree. In the yearly reports, each age's weeks must add up to its
printed yearly total, and the two sexes (in 1889, natives and foreign-born) to the week's total. Weeks split by New Year are joined, and dropped if one part is missing.
If the page itself is wrong, the printed cell is kept and listed. At least 90% of checks must pass.

## 6. Reporting

The result goes into RESULTS.md whichever way it falls.
