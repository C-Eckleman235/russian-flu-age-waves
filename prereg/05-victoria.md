# Prereg 05: does Victoria, Australia, show the London pattern?

**Data covered:** deaths by month, sex and age in the colony of Victoria, 1884–1895, from twelve yearly volumes of the *Statistical Register of
Victoria* ("Ages at Death: Summary by Months").
**In short:** the rules of [prereg 01](01-age-shift-across-waves.md) applied to the first place outside Europe. Only the differences are written out here.

## 1. What we had seen when this was written

- All our results so far, for every other place.
- **Victoria's whole 1890 table**, so the first wave's deaths by age. No baseline, expected or excess deaths have been worked out from it. Total deaths were
  high from March to May 1890. We also saw yearly totals for 1887–1890.
- For the other years, only whether the table exists. We looked at the text with its figures hidden.
- Newspapers of the time put influenza's arrival in Melbourne in late March 1890, and a second epidemic from mid-September 1891. A later official review calls 1891 a bad year for influenza.
- An Australian public health bulletin says most deaths in New South Wales in 1891 were over 60. **So we have a hint that the later wave hit the old**, though not about the first one.
- Census ages: over-60s grew from 39,021 in 1881 to 70,602 in 1891.

## 2. Predictions

H1 to H4 as in prereg 01. The age groups match exactly, so all four can be tested. H5 is reported.

## 3. What a result would mean

Before this test H1 is met in 3 of 5 places, H2 in 0 of 4, H3 in 4 of 5 and H4 in 3 of 4.

**If Victoria meets H1, the count becomes 4 of 6, which is two thirds. We will not call that "confirmed".** We have kept adding places and looking at the count
after each one, and a count checked often enough will touch any line by luck. It will be reported as "4 of 6 after four additions, 2 of 3 as first tested".
If Victoria fails, the count is 3 of 6.

## 4. Differences from prereg 01

1. **Seasons.** Prereg 01 ignores runs of high deaths centred on June to September, the northern summer. Here that becomes December to February.
   (A strict mirror would add March, but influenza arrived in March.)
2. **First wave.** The earliest run centred on or after 1 March 1890. A run centred between October 1889 and February 1890 came before influenza arrived. It is kept out of the
   baseline but not counted.
3. **Calendar windows,** as the sensitivity check: March–May 1890 and September–November 1891. The first was chosen knowing the 1890 totals, the second from newspapers.
4. **Population.** The yearly mean population printed in the registers, times each age group's share in the censuses of 1881, 1891 and 1901, interpolated between them. Shares come from
   one table in the 1901 census that covers all three. Infants use births in the year.
5. **Deaths with no age** count in the all-age total only. Both sexes are added together.

Model, wave rule, margins, 1,000 bootstrap draws and seed are unchanged. The code is `victoria.py`, which calls `confirmatory.py`.

**A known weakness.** Over-60s grew by 81% in ten years, and we only know their number at the censuses. If they grew faster early in the decade than late, the expected deaths would be a little off. The model's
own trend absorbs most of this, because it is fitted to the same population series. H3 doesn't use population by age except through that trend.

## 5. Transcription and checks

The tables are read by eye from the scans into `data/victoria_printed.txt`. For each sex, every row must add up to its printed yearly total. In every month, under 5, the five-year groups and "not specified" must add up to
"all ages". Under-1s are checked by row only. A cell that fails is re-read. If the page itself doesn't add up, the printed cell is kept and listed. At least 90% of
checks must pass. A year whose table is missing or unreadable is left out, and we say so.

## 6. Reporting

The result goes into RESULTS.md whichever way it falls.
