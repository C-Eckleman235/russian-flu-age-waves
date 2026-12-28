# Prereg 02: in the first wave, did infant deaths rise less than deaths at older ages?

**Data covered:** the weekly table of German cities in the *Veröffentlichungen des Kaiserlichen
Gesundheitsamtes*, 1887–1894 (`data/german_weekly.csv`, 63 cities).
**Where the idea comes from:** an unplanned comparison in the journal's *foreign* cities, reported in
[RESULTS.md](../RESULTS.md). In the first wave, infant deaths rose by a median 23% and deaths at age 1 and over by
50%, with the older group rising more in 15 of 17 cities. In later waves the two were about equal.

## 1. What we had seen when this was written

- All the foreign-city results above.
- Infant and older excess in Berlin, Munich, Hamburg, Breslau, Dresden and Nuremberg, from the
  journal's monthly tables. **These six are not counted.**
- `infant_gap.py` was tried on the foreign cities and on Berlin, Munich, Dresden and Breslau, all already seen. On the 12
  foreign cities it can count, L1 holds in 11 and L2 in 10. On calendar windows L1 holds in 10 of 11 and L2 in 7 of
  11, so we already know L2 is the weaker claim.
- For the other 57 cities: which weeks can be read, how many rows pass the arithmetic checks, and
  five pages (May to September) read by eye in transcription. **No expected deaths, excess or wave dates.**
- Contemporary writers and Valleron et al. (2010) describe the German first wave in general terms. Whether
  infants were hit is not something we have looked up for these cities.

## 2. Predictions

*Gap* = percent excess at age 1 and over, minus percent excess under 1, in the same wave.

- **L1:** the first-wave gap is above zero.
- **L2:** the first-wave gap is larger than the city's median gap in its later waves.

## 3. Verdicts

Each prediction is judged by the share of counted cities that meet it, under two ways of dating waves: the
detection rule and fixed calendar windows (section 5).

- **Supported:** at least two thirds of cities, under *both*.
- **Refuted:** half or fewer, under *both*.
- **Unresolved:** anything else.

Both are needed because the detection rule looks for weeks when *all* deaths are high. Most deaths are at age 1
and over, so it may pick weeks when that group in particular is high, which favours L1. Calendar windows don't
have that bias, but they dilute short waves.

At least 15 counted cities are needed; with fewer, the verdict is "unresolved".

We also report the median gap with an interval from resampling cities. It treats cities as independent, which they
aren't: they shared one epidemic. It is a description, not a test.

## 4. Which cities count

In the data file (`ocr_harness/german_series.py`): at least 100 dated weeks, at least 90% of rows passing the printed-rate
check, and at least 100 weeks with both under-1 deaths and births. These are the rules of deviation D8. Then, in `infant_gap.py`:

1. not one of the six cities in section 1;
2. at least 75 usable weeks before October 1889;
3. a first wave: the first one whose midpoint falls from 1 December 1889 to 31 August 1890, with at least 75% of its weeks readable;
4. at least 20 *expected* infant deaths in that wave.

L2 also needs at least one later wave with 75% of its weeks readable. Every city left out is listed with the reason.

## 5. Method

The model and the wave rule are those of prereg 01, sections 6 and 7, through the same code.

- Waves are dated on all-age deaths, with the printed population as offset. Calendar windows are those of prereg 01.
- Every wave, with two weeks either side, is left out of the baseline.
- Under 1: offset is births over the preceding 52 weeks. Age 1 and over: offset is printed population.
- If a city's printed population changes by more than 5% within nine weeks (suburbs annexed), its births are scaled
  up by the same proportion, as was done for Vienna in D8.
- Excess is observed over expected deaths in the readable weeks of the wave.

## 6. What this can't show

- These cities are new, but the journal and the country are not independent of the earlier ones. Support would mean the
  pattern is widespread in this source, not that it is universal.
- A gap could come from infants being less affected, or from infant deaths going unreported or being registered late.
- Under-1 deaths are few in the smaller cities, so a single city's result means little.
- No causes of death are used, and nothing here says which germ was responsible.

## 7. Reporting

The result is added to RESULTS.md and the write-up whichever way it falls.
