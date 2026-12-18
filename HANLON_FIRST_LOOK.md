# Hanlon London data: first look

Source: W. Walker Hanlon (2023), *Weekly Mortality by Cause of Death in London, 1870–1939*, UK Data Service, [10.5255/UKDA-SN-855064](https://reshare.ukdataservice.ac.uk/855064/). Keyed by hand from the Registrar General's Weekly Reports. **Open: "available to any user without the requirement for registration."** One 48 MB Stata file, 288,328 rows. Reproduce with `hanlon_london_waves.py`.

## What it contains, for our window

**Weekly deaths by cause and age, with no gaps in 1884–1896.** Six age brackets, all fully populated every year in that span:

**0–1, 1–5, 5–20, 20–40, 40–60, 60+**

Those are the same brackets the KGA used for its London/Moscow/Aachen table, because both derive from the same Registrar General returns. 24 cause categories, including `INFLUENZA`, `PNEUMONIA`, `BRONCHITIS`, `RESPIRATORY`, `OLD_AGE`, and an `ALL_CAUSES` category. Weekly birth counts too.

(Hanlon's other bracket schemes — 20–45, 45–65, 65+, 5–25, 25–45 — are empty for these years and only appear later in the series.)

## Preliminary signal: the age pattern does appear to shift

Share of deaths by bracket, in windows taken from the influenza-coded weekly peaks:

**Influenza-coded deaths**

| Wave | total | 0–1 | 1–5 | 5–20 | 20–40 | 40–60 | 60+ |
|---|---|---|---|---|---|---|---|
| W1 1889-90 (Dec–Feb) | 494 | 5.3% | 4.0% | 4.5% | **25.7%** | 36.2% | **24.3%** |
| W2 1891 spring (Apr–Jun) | 2,009 | 4.6% | 6.1% | 4.3% | 15.2% | 26.7% | 43.1% |
| W3 1891-92 (Dec–Feb) | 2,060 | 3.7% | 5.3% | 3.0% | 12.6% | 28.5% | 46.8% |
| W4 1893-94 (Nov–Feb) | 1,086 | 5.7% | 5.6% | 4.5% | 17.4% | 25.5% | 41.3% |
| W5 1895 (Feb–Apr) | 1,716 | 6.2% | 5.5% | 2.6% | **11.0%** | 25.1% | **49.6%** |

**All-cause deaths** (same windows)

| Wave | total | 0–1 | 1–5 | 5–20 | 20–40 | 40–60 | 60+ |
|---|---|---|---|---|---|---|---|
| W1 1889-90 | 28,903 | 19.2% | 14.3% | 5.4% | 13.7% | 20.6% | 26.8% |
| W2 1891 spring | 25,032 | 18.6% | 13.2% | 5.4% | 13.4% | 20.2% | 29.2% |
| W3 1891-92 | 30,724 | 19.3% | 15.5% | 4.4% | 10.7% | 19.0% | 31.0% |
| W4 1893-94 | 33,508 | 21.8% | 16.2% | 6.4% | 12.5% | 17.5% | 25.6% |
| W5 1895 | 23,822 | 19.7% | 12.8% | 3.8% | 10.5% | 19.3% | 34.0% |

The 60+ share of influenza deaths roughly doubles from the first wave to the later ones, while 20–40 falls by more than half. The all-cause series moves the same direction, more weakly, which is what you'd expect when background mortality dilutes the signal. That the two agree in direction is the reassuring part.

Also worth noting: **in London the first wave was not the deadliest.** The largest all-cause weeks in 1888–1896 are January 1892 and late February/March 1895, both well above January 1890. Influenza-coded deaths run 648 in 1890 against 2,336 in 1891 and 2,156 in 1895.

## Why this is not yet an answer

- **These are shares of deaths, not excess deaths per 10,000.** No population denominators, no baseline subtraction. A rising 60+ share can come partly from an aging population; London's population also grew. Needs the 1891 census by age.
- **Cause coding changed.** Influenza was barely used as a cause before 1890 (3 deaths in 1888, 5 in 1889), so the W1 influenza count of 494 may understate the first wave badly relative to later ones, when the label was fashionable. This is exactly the diagnostic-drift problem the problem page warns about, and it's why all-cause excess has to be the primary measure.
- **The windows are hand-drawn** and W1's may clip the peak. W2 is a spring wave, so comparing it to winter windows on all-cause mortality confounds season with wave.
- Weeks per year vary (51, 52 or 53) and years don't start on 1 January.

So: direction of travel is suggestive and matches Denmark's 1891–92 60+ burden, but a real answer needs Serfling-type baselines, denominators, and uncertainty.

## Verdict

**This is the single best source found so far.** It alone gives one city, weekly, six age brackets, every wave, with causes, for free, already machine-readable. It should probably be the pilot case: build the whole excess-mortality pipeline on London first, where no OCR is needed at all, then apply the same method to the OCR'd continental sources.
