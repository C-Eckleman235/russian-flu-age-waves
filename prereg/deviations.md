# Deviations from preregistration

Each entry: what changed, why, and whether we had seen results when we decided.

---

## D1 — 2026-12-18: disclosure, not a method change. Denmark's third wave is not a blind test of H1.

**What happened.** After freezing `prereg-age-shift-across-waves-v1`, we
identified PandemiX's Danish daily series as a candidate population, then
checked whether its age structure had already been published. It has, in part:

> Pedersen RK, Ingholt MM, Van Wijhe M, Andreasen V, Simonsen L. Identifying
> signature features of epidemic diseases from 19th century all-cause mortality
> data. *Am J Epidemiol.* 2025;194(2):460–468.
> [doi:10.1093/aje/kwae187](https://doi.org/10.1093/aje/kwae187)

They report the December 1891 – February 1892 Danish episode as influenza with
excess "with the greatest burden among those 60 years or older", their Gaussian
mixture cluster F, across all counties.

**Why it matters.** H1 and H3 predict exactly that for later waves. So for
**Denmark's 1891–92 wave specifically**, the direction of the result was in the
literature before we tested it. It is not an out-of-sample confirmation.

**What changes.** Nothing in the specification, the sample rules, the age
schema or the thresholds. Denmark stays in, estimated by the frozen method.
What changes is the *reporting*: Denmark's 1891–92 wave will be labelled as
**anticipated by prior work** wherever H1 and H3 counts are presented, and the
two-thirds thresholds will also be reported with Denmark excluded, so a reader
can see whether the result survives without it.

**Had we seen results?** Not ours. We had seen their published classification
of that one Danish episode, which is why this entry exists. We had not computed
any age-specific excess from the Danish data when this was written, and still
had not when it was committed.

**What remains genuinely out of sample in Denmark**, and why this is a
complement to their work rather than a duplication of it:

- **They found no first wave.** In their words, "our method did not reveal
  major excess mortality during the first 2 waves in winter 1889/90 and summer
  1891." Their unit is a *crisis* passing a z > 3 threshold; ours is excess
  measured in a pre-specified window whether or not it crosses a threshold. H2,
  about infants in the first wave, is therefore untouched by their result.
- **They do not mention 1893–94.** Our W4 is out of sample.
- **They never compare waves.** Their only cross-episode comparison is that
  1900 "was comparable to the 1891/92 pandemic."
- **They report no age-specific rates per population at risk** — only each
  band's share of excess and percent above baseline. Their single per-100,000
  figure is all-ages. H1, which is about the *rate* tripling, is not answerable
  from their output.
- **Their age bands differ and are coarser**: infants-with-stillbirths, 1–14,
  15–39, 40–60, 60+. `1–14` merges our 1–5 with most of 5–20, and `15–39`
  straddles our 5–20/20–40 boundary, so their bands cannot be aligned with
  London, Germany or Switzerland. Ours can.
- **They pool stillbirths with age 0** because the parish records do not always
  distinguish them. The published CSV does carry a separate `Stillborn`
  column, and we exclude it — but their stated reason is about the *source*
  records, so our infant counts may carry the same contamination. This is a
  limitation we inherit, not one we have fixed, and it will be stated with the
  H2 result.

---

## D2 — 2026-12-18: a pre-specified extension of H2 to infant-only cities

**What happened.** Counting the city cells in the already-OCR'd KGA foreign
weekly tables showed they carry about 25 European cities — London, Paris,
Copenhagen, Vienna, St Petersburg, Amsterdam, Stockholm, Brussels, Budapest,
Warsaw, Dublin, Rome, Moscow and others — weekly, across every wave.

These fail inclusion rule 1, which demands deaths by **age group**: the foreign
table gives total deaths, deaths **under 1 year**, and causes. Two age
categories, not six. They are therefore correctly excluded from H1 and H3.

**The extension.** H2 concerns infants alone, and "deaths under 1 year" is
exactly its numerator. The same table prints weekly **live births**, from
which an infant denominator can be built. So H2 — and only H2 — can be tested
in roughly 25 cities instead of four.

**Pre-specified now, before any of it is computed:**

- This is **secondary**, reported separately from the primary H2 count over
  the four full-schema populations. The primary test is unchanged.
- Inclusion: a city must appear on at least 100 of the OCR'd foreign pages,
  must have readable under-1 and birth columns, and must pass the same 90 %
  arithmetic-check floor.
- Denominator: the infant population approximated as the sum of live births
  over the preceding 52 weeks, with the approximation stated and its effect
  on wave-to-wave *ratios* argued to be second-order, since the same
  approximation applies to both waves being compared.
- Prediction, same as H2: first-wave infant excess below 20 per 10,000, and at
  least double that in the highest later wave, in at least two thirds of
  qualifying cities.
- If the birth column proves too unreliable to OCR, this extension is dropped
  entirely and reported as dropped, not replaced with a different denominator.

**Had we seen results?** No. No excess of any kind has been computed from the
foreign weekly tables. What had been looked at is which city names appear and
on how many pages, which inclusion rule 1 and the protocol's "what counts as
touching the data" both permit.

---

## D3 — 2026-12-22: Switzerland is a methods check, not a confirmatory population.

**What happened.** Section 4 listed Switzerland as "expected to qualify". It
does not. The 15-city age-specific series in Suter et al.'s repository starts
on 29 December 1889, so it has **no pre-pandemic years**, and inclusion rule 2
requires three. The protocol says the rules fix the list, not the expectation,
so the rule wins.

**What changes.** Switzerland is left out of every H1, H2 and H3 count. It
keeps the job it was brought in for: checking that we implement Suter et al.'s
method correctly, which we do (their published monthly values reproduce
exactly). Any Swiss age-by-wave estimate will be reported separately, labelled
as having no pre-pandemic baseline.

**Knock-on.** D2 refers to "the four full-schema populations". That number
was an expectation too. The count is whatever passes the section 4 rules.

**Had we seen results?** No age-specific excess had been computed for
Switzerland or for any other confirmatory population.

---

## D4 — 2026-12-22: Danish infant deaths change definition on 1 January 1892.

**What happened.** The Danish file has a "No age" column. Its yearly total is
steady near 2,800 through 1891 and drops to 623 in 1892. In the same step,
deaths at age 0 rise from 6,411 to 8,653. The two together barely move
(9,230 in 1891, 9,276 in 1892). So before 1892 most "No age" deaths appear to
be infants, and from 1892 they are filed under age 0.

**Why it matters.** Taken at face value, Danish infant mortality jumps by about
a third between the first wave and the later ones. That would push H2 towards
a false positive.

**Disclosure.** To diagnose this we looked at raw Danish deaths by year
(1878–1899) for ages 0, 1–4 and 60+, and at monthly totals and age-0 counts for
October 1889 – April 1890 and July 1891 – June 1892. Those months include
waves. No expected deaths, no excess and no wave dates were computed from
them, but the choice below is not blind to the raw counts.

**Decision (2026-12-22, agreed with Connor before any excess was computed).**
Danish infants are "age 0" plus "No age", in every year. About 600 "No age"
deaths a year after 1892 are probably not infants, and this puts them in the
infant band throughout, so the definition is at least the same in every wave.
H2 is also reported with Denmark left out, and with Danish age 0 alone.

---

## D5 — 2026-12-22: Dresden and Nuremberg are reported separately.

**Dresden** has no age-specific census figure of its own: the 1890 table pools
it with Leipzig and Chemnitz. It fails rule 3 as written. It is left out of the
H1-H3 counts and reported separately, using the pooled age split.

**Nuremberg** passes the rules on paper, but the source prints no 1890 table
for it, so most of its first wave is missing and there is nothing to compare
later waves with. It is left out of the H1-H3 counts, as non-analysable, not as
a failure.

**Had we seen results?** No excess had been computed for either.

---

## D6 — 2026-12-22: details the protocol left open, fixed before running.

None of these had been tried on any confirmatory population when written.

- **Populations in the count:** Berlin, Munich, Hamburg, Breslau, Denmark, so
  long as each still passes rule 4 with its last pages in. With five, "two
  thirds" means four. One that has no first wave, or no later wave, under
  section 7 is non-analysable and the denominator shrinks.
- **Resolution:** monthly for cities, weekly for Denmark.
- **Offset:** log(population x days in the period), because months differ in
  length. Monthly dates are placed on the 15th.
- **City totals:** mid-year population from inverting the printed rates, using
  whichever annualisation convention gives the lower scatter within the year,
  interpolated linearly between years.
- **City age split, 40-60 and 60+:** the city's own 1890 census shares, held
  constant. H1 compares a city with itself, so the split cancels unless it
  drifted.
- **City 20-40 (H4 only):** the census gives 15-40; it is scaled by Berlin's
  1890 ratio of 20-40 to 15-40 (0.814).
- **City 1-5 and 5-20:** no usable denominator. Total population is the offset
  and no rate is reported.
- **City infants:** live births in the calendar year less 0.67 x infant
  deaths in the same year (the usual person-years approximation for high
  infant mortality), placed at mid-year and interpolated.
- **Breslau 1891:** all-age deaths are the sum of the ages, not the printed
  preliminary totals. Elsewhere all-age deaths are the printed total.
- **Baseline:** exactly section 6. Every section 7 wave, including any before
  October 1889, is removed with two periods either side.
- **H1 when the first-wave 60+ excess is zero or negative:** the ratio is
  undefined. It counts as met if the highest later rate is positive, and is
  flagged.
- **H2, "at least double":** highest later infant rate greater than
  2 x max(first-wave rate, 0), and positive.
- **H3:** 60+ excess over all-age excess, first wave against all later waves
  pooled. If the first wave's all-age excess is not positive, non-analysable.
- **Bootstrap:** 1,000 draws; each resamples the baseline rows, refits, and
  draws negative-binomial counts around the refitted expectation.
- **Fixed windows (sensitivity):** a month belongs if 15 or more of its days
  fall inside the window.

## Data note, 2026-12-22: six monthly pages keyed by eye instead of by OCR.

The last OCR run hung and returned nothing. The 15 city-years on those six pages
(`ocr_harness/keyed_pages.py`) were read from the scans instead, for every city on
the pages and not only the ones that were short. All 15 blocks pass the same test as
the rest: every age column adds up to its printed year total. Rows that fall short
do so by 1–3 deaths; for Vienna 1886 (12) and Breslau 1892 (2) the footnotes give the
same number as deaths of unknown age. No rule or threshold changed. Breslau
now meets the 90% bar (91.7%), so all five counted populations are in.

**Had we seen results?** No waves had been dated and no excess computed for any
of these cities when this was written and committed.

## D7 — 2026-12-22: a crash fixed in the frozen code, after Berlin's output had been seen.

**What happened.** On the first real run `confirmatory.py` analysed Berlin and then
stopped with an error on the next city. Five city-years have no readable
printed death rates, so no population (Breslau 1887, Hamburg 1887 and 1890, Munich 1889,
Nuremberg 1887). The code passed those blanks into the interpolation instead of
interpolating across them.

**What changed.** One line: blank years are dropped before interpolating. This is
what D6 already specified ("interpolated linearly between years"). No
threshold, window, model or sample rule changed.

**Had we seen results?** Yes, Berlin's, under both the rule-based and the fixed
windows, plus the fixed-window wave dates for Munich. Berlin has no blank years, so the fix cannot change
it, and we checked that its output is identical before and after.

## D8 — 2026-12-22: working rules for the D2 infant extension, before running it.

D2 fixed the inclusion bar, the denominator and the prediction. It left these open:

**Data** (`ocr_harness/foreign_series.py` → `data/foreign_weekly.csv`)
- *Dates.* A row's week is the one in the table's caption, unless the row says
  "bis <date>", which gives its own week-ending date. Those rows are complete weeks
  reported late, not part-weeks: their printed annual rates fit seven days as often as
  the others do (95.2% against 94.2%).
- *Repeated weeks.* The copy that passes the checks is kept. If a week is printed twice
  with different counts and the following week never appears, the date is treated as a
  slip and the later row moved on a week (9 rows; one is Vienna, 25 January 1890).
- *The 90% check.* The printed rate must follow from deaths and any population printed
  for that city within a year, because the journal updated the two at different times,
  and under-1 deaths must not exceed all deaths. Blank rows are "not reported" and do
  not count as failures. Failing rows are left out.
- *"Readable under-1 and birth columns"* means at least 100 weeks with both.
- *Misread cells.* Under-1 or birth counts more than three times above or below the median
  of the surrounding eight weeks are treated as missing. All 14 foreign tables from
  7 December 1889 to 8 March 1890 were compared with the scans by eye with no OCR
  differences found. Of the other out-of-line under-1 counts outside June–September that
  could be seen on the scans, two were OCR errors, now corrected (`FIX`).

**Which cities.** 20 pass. London also passes but is never counted: section 4 already bars
it, and its infants had been examined. Venice fails the checks (89.5%). Odessa, Moscow and
Glasgow print no usable births or under-1 deaths. Vienna's suburbs have too few weeks.

**Test** (`infant_extension.py`)
- Waves are dated by the section 7 weekly rule on all-age deaths, with the frozen model
  and `confirmatory.py`'s functions. All weeks from 1887 are used. For Vienna the
  population and births are scaled for the suburbs annexed in 1891.
- Infants = mean weekly births over the preceding 52 weeks × 52, needing 26 readable weeks.
- A wave is estimated if at least 75% of its weeks are readable, and scaled up for the rest.
  A city counts if its first wave and at least one later wave can be estimated.
- H2's thresholds and refutation clause apply unchanged. Also reported: the fixed calendar
  windows, and the count without Copenhagen, which overlaps with Denmark.

**Known weakness, stated in advance.** The code was tried on London only. There the first-wave
infant figure moved between about 0 and 34 per 10,000 depending on where the baseline starts and
which weeks it leaves out, on the same deaths. The 20-per-10,000 line sits inside that range, so
a single city's pass or fail is weak evidence. The journal also misprints London's under-1 deaths
for the week ending 4 January 1890 (650; the English returns have 398).

**Had we seen results?** No wave dated and no excess computed for any of the 20 cities. We had
seen the primary results, London's infants, and the raw under-1 counts while checking scans.

**Correction, same day, after the run.** The text above says 20 cities pass; the count is 21
(22 with London). That was a miscount when writing this entry: the rules, the committed data file and the
code already gave 21, and all 21 were run.

## Data note, 2026-12-22: five German weekly pages keyed by eye

The five weekly pages lost in the hung run (`ocr_harness/keyed_weekly.py`) were read from the
scans: 294 rows across five weeks, May–September. 290 of the 291 with figures agree with the printed
death rate; Stettin, May 1889, is off by 0.1. No pre-registered test uses them.

## D9 — 2026-12-28: Elberfeld and Dresden now have their own 1890 ages.

**What happened.** Both failed only rule 3 of section 4, for want of a city age table. Neefe's *Statistisches
Jahrbuch Deutscher Städte* 3 (1893), pp. 276–279, prints the 1890 census in five-year groups for 47 cities. The figures for
both were read by eye (`data/city_age_1890_added.csv`); with people of unknown age they add up to 276,522 and 125,899.

**What changes.** Under section 4 both now qualify, so H1–H4 are run for them by `added_cities.py`, with nothing else
changed. The published verdicts stay as they are. The count with these two added is reported beside them, not in place of them.

**Had we seen results?** Dresden, yes: it was reported separately with a pooled age split, and H1, H2 and H3
were all unmet. Including it can only count against us. Elberfeld, no: no wave dated and no excess computed. Elberfeld's infants
are also in prereg 02, frozen the same day before either was run.

## D10 — 2026-12-28: Brussels was wrongly left out of the infant extension.

**What happened.** A bug in matching city names dropped every city spelled with an umlaut. In the foreign table that hid
Brussels ("Brüssel"), and a hyphen hid New York. Both pass D8's rules and should have been run on 22 December.

**What changes.** The name matching is fixed (`ocr_harness/weekly_parse.py`). The rows for the 22 cities already in the file are identical
before and after. `infant_extension.py` and `infant_exploratory.py` are rerun with the two cities added. New York's series starts after the first
wave, so it can't be tested. Part of Prague's record ("Prag u. Vororte", 89 rows) is still not matched and is left alone.

**Had we seen results?** All the other cities', yes. Brussels' and New York's, no.

## D11 — 2026-12-28: two reading errors fixed in the German weekly table, after the first run of prereg 02.

**What happened.** The first run gave infant excesses of +508% in Cologne and +849% in Leipzig, which can't be right. Both causes were
footnote marks read as digits.

1. *Population.* "9) 261 105" was read as 9,261,105. That is 27 rows in six cities, mostly January to March 1889. The printed-rate check missed
   it because D8 lets the rate match any population printed within a year. Populations more than three times above or below the city's
   median are now blanked.
2. *Infant deaths.* "46" with note 4 was read as "464". An old repair step split that correctly into 46 and 4, but took the 4 for
   the under-1 count, overwriting the real one (6), which was read properly from its own cell. It hit 1,391 rows as parsed, in ten German
   cities, chiefly Bremen, Dresden, Breslau, Freiburg, Halle and Potsdam. The note number is now thrown away.

**What it doesn't touch.** No foreign rows were affected by the second error, and the foreign data file is identical before and
after. The primary tests use the monthly tables, which are read by other code.

**Had we seen results?** Yes, the whole first run. No rule, threshold, window or city list changed. All versions reach the same verdicts:

| | L1, waves by rule | L1, calendar | L2, waves by rule | L2, calendar |
|---|---|---|---|---|
| as frozen | 34 of 39 | 39 of 46 | 30 of 37 | 31 of 46 |
| population fixed | 37 of 40 | 42 of 46 | 33 of 38 | 34 of 46 |
| both fixed (reported) | 37 of 40 | 42 of 46 | 34 of 38 | 36 of 46 |

The first run's output is kept in `data/results_gap_rule_as_frozen.json` and `results_gap_fixed_as_frozen.json`.

## D12 — 2026-12-28: prereg 05's words and its code disagree about the summer before Victoria's first wave.

**What happened.** The text says a run of high deaths centred between October 1889 and February 1890 is kept out of the baseline but not counted as a wave. The frozen code
drops runs centred December to February first, so the one run this applied to (November 1889 to May 1890, centred in mid-February) stayed *in* the baseline.

**What we did.** The frozen code's result is the one reported. `victoria.py --windows text` does what the words say, and is reported beside it.

**Had we seen results?** Yes. The clash was found while writing up the first run. It can't change the verdict: neither reading gives Victoria a first wave.

## D13 — 2026-12-29: prereg 06 doesn't say what to do when the *City Record* disagrees with itself.

**What happened.** For 1888–1890, a week's figures appear in its own issue and again in the next seven. In four weeks the two differ (20 October 1888; 27 July, 19 October and 2 November 1889).
In two of them the reprints clearly have the wrong number: "one month to one year" holds everyone from one month to five years.

**What we did.** The week's own table is used if its ages add up to its printed totals, otherwise the reprints. That means the own table for the three 1889 weeks and the reprints for 1888.
The Board of Health's 1889 report agrees with the own table in all three. `ocr_harness/newyork_series.py --reprints` shows the other choice.

**Had we seen results?** No. The weekly figures had been read, but no expected deaths, excess or wave dates had been worked out. This was committed before the test was run.
