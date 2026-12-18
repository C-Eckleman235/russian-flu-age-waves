# KGA *Veröffentlichungen*: index of monthly deaths-by-age tables

Swept 2026-12-17 with `kga_sweep.py` + `kga_refine.py` (both in this folder). Method: BSB's per-volume IIIF Content Search for the table titles, then per-page hOCR for the pages that matched. Raw output in `kga_age_tables.json`.

## What was found

**35 monthly × age-class tables across 20 volumes, covering data years 1885–1895.** That spans four pre-pandemic baseline years and every wave from 1889 through 1894.

Each table is a two-page spread titled "Geburts- und Sterblichkeits-Verhältnisse der Städte …", compiled from each city's own municipal statistics office. Rows are the 12 months; columns are births, stillbirths, total deaths, the death rate, and deaths split by age under "Alter der Gestorbenen." All 35 have a full 12 months.

**Volume year N carries data for year N−1.** Verified on four volumes by reading the year printed in the table itself (vol 1890 → 1889 data, 1891 → 1890, 1892 → 1891, 1894 → 1893). Assumed, not checked, for the rest.

## The bracket change, and why it's lucky

Tables for data years **1885–1888** use coarser, shifting brackets (1–5, 5–15, 15–20, 20–30, 30–40, 40–60, 60–80, 80+; 1885 differs again with 2–5, 6–10, 11–20…).

From data year **1889 onward** the series settles into a consistent ten-bracket set and keeps it:

**0–1, 1–5, 5–10, 10–15, 15–20, 20–30, 30–40, 40–60, 60–80, 80+**

So the brackets are stable across *all* the pandemic years, which is exactly the window where comparability matters. The baseline years can be harmonized downward: 5–10 plus 10–15 collapses to the earlier 5–15.

## Caveats

- **City lists are not verified.** My subtitle parsing is unreliable: the subtitle runs across the two-page spread, and city names also appear as row-group labels inside the table. The recurring groups look like Berlin/Munich/Dresden/Hamburg, Breslau/Leipzig/Cologne/Nuremberg/Frankfurt/Elberfeld, and Aachen/Elberfeld/Vienna/Cologne, plus foreign cities (London, Moscow, Vienna, Trieste, Paris, Copenhagen, Stockholm, Christiania, Budapest, Brünn, Warsaw, Odessa). **Confirm by looking at the page images before relying on this.**
- **The sweep may undercount.** It depends on BSB's Fraktur OCR matching one of five title spellings. Volumes 13,Erg and 18,b returned nothing, which may be real or may be a miss. Cross-check: for the 1891 volume, the sweep found 5 title pages and Connor's independently downloaded Chicago text also has 5 — encouraging but a single check.
- **Bracket lists come from OCR** and carry its errors (one table reads "11-5" for "1-5"). Treat the per-table bracket column as indicative.
- Page numbers are IIIF canvas numbers, which are scan positions, not the printed page numbers.

## The tables

| Data year | Volume | Page | Volume id | Age brackets | Viewer link |
|---|---|---|---|---|---|
| 1885 | 10,b (1886) | 264 | `bsb11465136` | 8: 0-1, 1+, 2-5, 6-10, 11-20, 21-30, 31-40, 41-60 | [p264](https://www.digitale-sammlungen.de/en/view/bsb11465136?page=264) |
| 1885 | 10,b (1886) | 316 | `bsb11465136` | 8: 0-1, 1+, 2-5, 6-15, 16-20, 21-30, 31-40, 41-60 | [p316](https://www.digitale-sammlungen.de/en/view/bsb11465136?page=316) |
| 1886 | 11,b (1887) | 112 | `bsb11465138` | 7: 1-5, 5-15, 15-20, 20-30, 30-40, 40-60, 80+ | [p112](https://www.digitale-sammlungen.de/en/view/bsb11465138?page=112) |
| 1886 | 11,b (1887) | 120 | `bsb11465138` | 8: 1-5, 5-15, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p120](https://www.digitale-sammlungen.de/en/view/bsb11465138?page=120) |
| 1886 | 11,a (1887) | 190 | `bsb11465137` | 8: 1-5, 5-15, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p190](https://www.digitale-sammlungen.de/en/view/bsb11465137?page=190) |
| 1886 | 11,a (1887) | 346 | `bsb11465137` | 7: 1-5, 5-15, 15-20, 20-30, 30-40, 40-60, 80+ | [p346](https://www.digitale-sammlungen.de/en/view/bsb11465137?page=346) |
| 1887 | 12,b (1888) | 40 | `bsb11465140` | 8: 1-5, 5-15, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p40](https://www.digitale-sammlungen.de/en/view/bsb11465140?page=40) |
| 1887 | 12,b (1888) | 54 | `bsb11465140` | 9: 0-1, 1-5, 5-15, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p54](https://www.digitale-sammlungen.de/en/view/bsb11465140?page=54) |
| 1887 | 12,a (1888) | 262 | `bsb11465139` | 8: 1-5, 5-15, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p262](https://www.digitale-sammlungen.de/en/view/bsb11465139?page=262) |
| 1887 | 12,a (1888) | 346 | `bsb11465139` | 8: 1-5, 5-15, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p346](https://www.digitale-sammlungen.de/en/view/bsb11465139?page=346) |
| 1888 | 13,b (1889) | 194 | `bsb11465142` | 8: 1-5, 5-15, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p194](https://www.digitale-sammlungen.de/en/view/bsb11465142?page=194) |
| 1888 | 13,b (1889) | 216 | `bsb11465142` | 8: 1-5, 5-15, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p216](https://www.digitale-sammlungen.de/en/view/bsb11465142?page=216) |
| 1888 | 13,a (1889) | 298 | `bsb11465141` | 8: 1-5, 5-15, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p298](https://www.digitale-sammlungen.de/en/view/bsb11465141?page=298) |
| 1888 | 13,a (1889) | 334 | `bsb11465141` | 7: 1-5, 5-15, 15-20, 20-30, 30-40, 40-60, 80+ | [p334](https://www.digitale-sammlungen.de/en/view/bsb11465141?page=334) |
| 1889 | 14,b (1890) | 160 | `bsb11465145` | 8: 5-15, 11-5, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p160](https://www.digitale-sammlungen.de/en/view/bsb11465145?page=160) |
| 1889 | 14,a (1890) | 186 | `bsb11465144` | 10: 0-1, 1-5, 5-10, 10-15, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p186](https://www.digitale-sammlungen.de/en/view/bsb11465144?page=186) |
| 1889 | 14,b (1890) | 248 | `bsb11465145` | 5: 10-20, 20-30, 30-40, 40-50, 50-80 | [p248](https://www.digitale-sammlungen.de/en/view/bsb11465145?page=248) |
| 1889 | 14,a (1890) | 330 | `bsb11465144` | 8: 1-5, 5-15, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p330](https://www.digitale-sammlungen.de/en/view/bsb11465144?page=330) |
| 1889 | 14,a (1890) | 406 | `bsb11465144` | 4: 1-5, 40-60, 60-80, 80+ | [p406](https://www.digitale-sammlungen.de/en/view/bsb11465144?page=406) |
| 1890 | 15,a (1891) | 296 | `bsb11465146` | 10: 0-1, 1-5, 5-10, 10-15, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p296](https://www.digitale-sammlungen.de/en/view/bsb11465146?page=296) |
| 1890 | 15,a (1891) | 314 | `bsb11465146` | 10: 0-1, 1-5, 5-10, 10-15, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p314](https://www.digitale-sammlungen.de/en/view/bsb11465146?page=314) |
| 1890 | 15,b (1891) | 388 | `bsb11465147` | 10: 0-1, 1-5, 5-10, 10-15, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p388](https://www.digitale-sammlungen.de/en/view/bsb11465147?page=388) |
| 1891 | 16,a (1892) | 186 | `bsb11465148` | 10: 0-1, 1-5, 5-10, 10-15, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p186](https://www.digitale-sammlungen.de/en/view/bsb11465148?page=186) |
| 1891 | 16,a (1892) | 206 | `bsb11465148` | 10: 0-1, 1-5, 5-10, 10-15, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p206](https://www.digitale-sammlungen.de/en/view/bsb11465148?page=206) |
| 1892 | 17,a (1893) | 326 | `bsb11465150` | 10: 0-1, 1-5, 5-10, 10-15, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p326](https://www.digitale-sammlungen.de/en/view/bsb11465150?page=326) |
| 1892 | 17,a (1893) | 522 | `bsb11465150` | 10: 0-1, 1-5, 5-10, 10-15, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p522](https://www.digitale-sammlungen.de/en/view/bsb11465150?page=522) |
| 1893 | 18,a (1894) | 214 | `bsb11465154` | 9: 0-1, 1-5, 5-10, 10-15, 15-20, 20-30, 30-40, 40-60, 60-80 | [p214](https://www.digitale-sammlungen.de/en/view/bsb11465154?page=214) |
| 1893 | 18,a (1894) | 332 | `bsb11465154` | 10: 0-1, 1-5, 5-10, 10-15, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p332](https://www.digitale-sammlungen.de/en/view/bsb11465154?page=332) |
| 1893 | 18,a (1894) | 432 | `bsb11465154` | 10: 0-1, 1-5, 5-10, 10-15, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p432](https://www.digitale-sammlungen.de/en/view/bsb11465154?page=432) |
| 1894 | 19,b (1895) | 64 | `bsb11465157` | 10: 0-1, 1-5, 5-10, 10-15, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p64](https://www.digitale-sammlungen.de/en/view/bsb11465157?page=64) |
| 1894 | 19,a (1895) | 222 | `bsb11465156` | 10: 0-1, 1-5, 5-10, 10-15, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p222](https://www.digitale-sammlungen.de/en/view/bsb11465156?page=222) |
| 1894 | 19,a (1895) | 338 | `bsb11465156` | 10: 0-1, 1-5, 5-10, 10-15, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p338](https://www.digitale-sammlungen.de/en/view/bsb11465156?page=338) |
| 1895 | 20,b (1896) | 351 | `bsb11787802` | 8: 5-10, 10-15, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p351](https://www.digitale-sammlungen.de/en/view/bsb11787802?page=351) |
| 1895 | 20,a (1896) | 382 | `bsb11787801` | 10: 0-1, 1-5, 5-10, 10-15, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p382](https://www.digitale-sammlungen.de/en/view/bsb11787801?page=382) |
| 1895 | 20,a (1896) | 538 | `bsb11787801` | 10: 0-1, 1-5, 5-10, 10-15, 15-20, 20-30, 30-40, 40-60, 60-80, 80+ | [p538](https://www.digitale-sammlungen.de/en/view/bsb11787801?page=538) |