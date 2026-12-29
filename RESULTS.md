# Confirmatory results (run 2026-12-22)

Frozen protocol: `prereg/01-age-shift-across-waves.md`, deviations D1–D8. Code:
`confirmatory.py`. Outputs: `data/results_rule.json` (primary),
`results_fixed.json` (calendar windows), `results_rule_age0.json` (Danish
infants as "age 0" only). London is exploratory and is not counted here.

**In short: London's pattern was not cleanly confirmed.** The infant prediction
failed. The elderly prediction met its threshold by the narrowest margin and
does not survive either check on it.

## Who could be tested

All five counted populations passed the inclusion rules. Only three have both a
first wave and a later one under the section 7 rule: **Berlin, Munich,
Denmark**. Breslau and Hamburg have no detected wave in winter 1889–90, so they are
non-analysable and the denominator is three. All five have complete data
from before November 1889, so no first wave is truncated.

| | waves counted from October 1889 |
|---|---|
| Berlin | Dec 1889–Jan 1890, Nov–Dec 1891, Nov–Dec 1893 |
| Munich | Jan–Feb 1890, Jan–Feb 1892, Nov–Dec 1893 |
| Denmark | 26 Dec 1889–13 Mar 1890, 1–15 Jan 1891, 19 Nov 1891–21 Apr 1892, 5–26 Jan 1893, 9 Nov 1893–1 Mar 1894, 21 Mar–9 May 1895 |
| Breslau (no first wave) | Aug–Dec 1891, Oct–Dec 1893 |
| Hamburg (no first wave) | Sep–Dec 1891 |

## Primary analysis

Excess deaths per 10,000 of that age; 95% intervals in brackets.

| | Berlin | Munich | Denmark |
|---|---|---|---|
| 60+, first wave | 51 (35 to 67) | 54 (30 to 74) | 35 (27 to 44) |
| 60+, highest later wave | 82 (67 to 96) | 56 (33 to 76) | 222 (211 to 233) |
| **H1** ratio > 1.5 | 1.60, met | 1.04, not met | 6.38, met |
| Infants, first wave | 87 (−44 to 210) | 117 (15 to 213) | 37 (3 to 70) |
| Infants, highest later wave | 124 (6 to 224) | 181 (95 to 269) | 140 (91 to 186) |
| **H2** first < 20, later at least double | not met | not met | not met |
| 60+ share of excess, first to later | 22% to 34% | 26% to 32% | 34% to 54% |
| change in share, 95% interval | −0.15 to 0.38 | −0.16 to 0.25 | 0.07 to 0.31 |
| 20–40, first / highest later | 6.2 / 2.1 | 6.9 / 2.5 | 4.1 / 6.0 |

## Verdicts

| | primary | without Denmark (D1) | calendar windows | Danish age 0 only |
|---|---|---|---|---|
| H1 elderly | **2 of 3, met** | 1 of 2, not met | 3 of 5, not met | 2 of 3 |
| H2 infants | **0 of 3, refuted** | 0 of 2, refuted | 2 of 5, refuted | 1 of 3, refuted |
| H3 share | **3 of 3 rise, but see below** | 2 of 2 rise | 2 of 4 | 3 of 3 |
| H4 working ages | 2 of 3 | 2 of 2 | 3 of 5 | 2 of 3 |

- **H1: threshold met, fragile.** Berlin clears 1.5 by 0.1. Denmark's 1891–92 wave
  was already described as hard on the old by Pedersen et al. (D1), so it is not
  an independent confirmation. Without it, or with calendar windows, H1 is
  neither met nor refuted.
- **H2: refuted** by section 9. First-wave infant excess is above 20 in all three.
  Berlin's interval is very wide and includes zero, so for Berlin alone this is weak
  evidence. On calendar windows it is above 20 in 3 of 5.
- **H3: the protocol gives two answers.** The share rises in all three (section 3:
  met). Section 9 also calls H3 refuted if the share is flat within its
  interval in a majority, and it is in Berlin and Munich. We report it as **not
  supported**, the stricter reading. The two clauses should not have been able to
  conflict; that is a drafting fault in the protocol.
- **H4: 2 of 3.** Denmark's 20–40 rate rose. No threshold was set in advance.
- **H5: can only be tested in Denmark**, where it holds: the 60+ population
  share changed by −2.0% against about +60% for its share of excess. The cities use one
  fixed 1890 age split, so ageing there cannot be ruled out from these data.

## Reported separately (D5)

**Dresden** goes the other way: 60+ excess 77 in the first wave, 32 in the
later one (ratio 0.42), and H1, H2 and H3 are all unmet. **Nuremberg** has no
table of 1890 deaths and is non-analysable.

## Read after seeing the results (not pre-registered)

- Berlin, Munich and Dresden had a harder first wave for the over-60s (51–77 per
  10,000) than London (34) or Denmark (35). A high start makes a 1.5-fold rise harder.
- The monthly rule needs two consecutive high months, so a short wave inside
  one month is missed. That may be why Breslau and Hamburg show no first wave: on calendar
  windows Breslau's over-60s do show an excess that winter (52, 24 to 80).
- City infant deaths swing widely with summer diarrhoea, so their baselines are
  noisy and the intervals are wide.
- D4 mattered. With Danish "age 0" alone, first-wave infants come out at −2 and
  Denmark passes H2. The relabelling on 1 January 1892 would have produced a false pass.

## Infant extension: 21 foreign cities (D2, rules in D8; run 2026-12-22)

Secondary, reported apart from the primary H2 above. Code: `infant_extension.py`;
outputs `data/results_infants_rule.json`, `results_infants_fixed.json`.

**H2 is refuted here too, by the section 9 clause.** 17 of the 21 cities could be tested.
**6 of 17** met the prediction (two thirds were needed) and first-wave infant excess was over
20 per 10,000 in **11 of 17**, more than half.

| City | first wave starts | first wave | highest later wave | H2 |
|---|---|---|---|---|
| Amsterdam | 1889-12-18 | +46 (+9 to +80) | +225 (+156 to +279) | not met |
| Brünn | 1889-12-18 | +161 (+18 to +275) | +288 (+170 to +393) | not met |
| Budapest | 1889-12-25 | +45 (+14 to +73) | +179 (+127 to +228) | not met |
| Christiania | 1889-09-18 | −72 (−164 to +11) | +247 (+156 to +322) | met |
| Dublin | 1890-01-01 | +16 (−36 to +59) | +50 (+11 to +83) | met |
| Edinburgh | 1889-12-04 | +113 (+50 to +172) | +142 (+89 to +196) | not met |
| Graz | 1890-01-15 | +131 (+21 to +234) | +166 (+69 to +250) | not met |
| Krakau | 1889-12-25 | +61 (+8 to +110) | +106 (+28 to +171) | not met |
| Lemberg | 1889-12-18 | +99 (−9 to +193) | +161 (+69 to +248) | not met |
| Liverpool | 1889-12-18 | +11 (−15 to +33) | +97 (+52 to +137) | met |
| Lyon | 1889-12-11 | +18 (−16 to +50) | +180 (+127 to +226) | met |
| Paris | 1889-09-25 | +0 (−15 to +14) | +38 (+12 to +62) | met |
| Rom | 1889-11-27 | +34 (+6 to +58) | +127 (+97 to +158) | not met |
| St Petersburg | 1889-11-27 | +24 (−7 to +55) | +122 (+76 to +162) | not met |
| Stockholm | 1889-12-11 | +26 (−7 to +56) | +186 (+121 to +244) | not met |
| Warschau | 1889-10-09 | +52 (−9 to +109) | +243 (+162 to +329) | not met |
| Wien | 1889-12-11 | +13 (−23 to +48) | +103 (+62 to +142) | met |

Excess deaths under 1 per 10,000 infants, 95% intervals. City names as the journal prints them.
Not testable: Copenhagen and Manchester (no first wave), Prague and Trieste (births not
printed early enough to cover it).

**How firm is that?**
- *The failure to confirm is firm.* On calendar windows 6 of 16 meet it (5 of 15 without Copenhagen).
- *The "over 20 in more than half" is not.* On calendar windows it is 7 of 16, which would
  not refute. Only 2 of 17 intervals lie wholly above 20, and 2 wholly below.
- *Two of the six passes are hollow.* In Paris and Christiania the rule's first wave is a small rise
  in September–October 1889, before the pandemic arrived. Their real first waves come
  out at about 38 and 39, so without that quirk it would be 4 of 17. We keep the 6 the rule gives.

### Unplanned: infants against everyone else

Looked at only after the result above, so it is a lead and not a test
(`infant_exploratory.py`). In the winter 1889–90 wave, deaths under 1 rose by a median
**23%** over expected and deaths at 1 and over by **50%**; the older group rose more in **15 of 17**
cities. Across 81 later waves the medians were 28% and 30%, and the older group rose
more in 48. So infants were not spared in the first wave, but they were hit less hard than
everyone else, and that gap mostly closed later. The first wave here means the first
one centred after 1 December 1889, a cut chosen after seeing the dates. In Warsaw it skips a
longer wave from October 1889 and uses a small one in February–March.

### What this does to the London comparison

London's near-zero first-wave infant figure is less solid than we had written. On the same deaths it
runs from about 0 to 34 per 10,000 depending on which years and weeks count as normal.
With the German cities' wide intervals as well, "London differs from Germany" is suggested by
these data, not shown. London and Denmark look alike for the over-60s, but not clearly for
infants (Denmark 37, 3 to 70).

## Infants against everyone older: 46 German cities (prereg 02; run 2026-12-28)

The unplanned lead above, tested on cities whose infant deaths we had not analysed. Rules:
[prereg 02](prereg/02-infant-gap-first-wave.md), frozen before the run. Code: `infant_gap.py`. *Gap* is percent excess at age 1
and over minus percent excess under 1.

| | waves by the detection rule | calendar windows | verdict |
|---|---|---|---|
| **L1** older people's deaths rose more than infants' in the first wave | 37 of 40 (92%) | 42 of 46 (91%) | **supported** |
| **L2** that gap was larger than in the city's later waves | 34 of 38 (89%) | 36 of 46 (78%) | **supported** |
| median rise in the first wave, infants and older | 40% and 84% | 6% and 31% | |
| median gap in points, resampling cities | 48 (32 to 57) | 23 (18 to 30) | |

- **Infants were not spared.** Their deaths rose too, by a median of 40% during the detected waves. They rose about half as much as
  everyone else's.
- **Two reading errors were found and fixed after the first run** (deviation D11). The verdicts were the same before the fix, though L2 on
  calendar windows then passed by a single city (31 of 46).
- The cities shared one epidemic and one journal, so this is not 46 separate confirmations, and the intervals ignore that.
- Late or missing registration of infant deaths could produce the same pattern.

## Two more cities for the main test (D9; run 2026-12-28)

Dresden and Elberfeld now have their own 1890 census ages (`added_cities.py`).

- **Dresden:** 60+ excess 64 per 10,000 in the first wave and 27 in the later one. H1, H2 and H3 are not met; H4 is.
- **Elberfeld:** the monthly rule finds no waves, so it can't be tested. On calendar windows its 60+ excess is 120 in
  the first wave and 65 in the highest later one, so H1 is not met.

| H1, over-60s | published | with the two added |
|---|---|---|
| waves by rule | 2 of 3 | **2 of 4** |
| calendar windows | 3 of 5 | **3 of 7** |

**With more places, the over-60s prediction no longer reaches its two-thirds threshold.** With Dresden added, H2 stands at 0 of 4,
H3 at 3 of 4 and H4 at 3 of 4.

## Norway (prereg 03; run 2026-12-28)

Nine yearly tables, read by eye after the rules were frozen; 1,547 of 1,547 checks against printed totals pass. No deviations.

| | waves by rule | calendar windows |
|---|---|---|
| 60+ excess per 10,000, first wave | 25 (10 to 40) | 18 (6 to 30) |
| 60+ excess, worst later wave (1891–92) | 83 (72 to 97) | 73 (62 to 84) |
| ratio (H1 needs more than 1.5) | **3.4, met** | **4.0, met** |
| 60+ share of excess, first to later | 16% to 52% | 20% to 63% |
| change in share, 95% interval | 0.25 to 0.49 | 0.24 to 0.64 |

- **H1 now stands at 3 of 5** (4 of 8 on calendar windows). That is still under two thirds, so it stays **not confirmed**.
- **H3 now rises in 4 of 5**, clearly in 2 (Denmark and Norway). Most are still flat within their intervals, so by the
  stricter reading it stays **not supported**. Calendar windows: 4 of 7.
- **H3 in towns and countryside separately** (not counted): the share rises clearly in both, on both sets of windows.
- **H5:** holds. Over-60s went from 11.39% to 11.51% of the population between the first and last waves (+1.1%), while their share of
  the excess more than tripled.
- **15–29 and 30–59, no verdict:** the 15–29 excess was highest in the first wave (7.0 per 10,000, then 2.0 to 2.9). For 30–59 the
  first wave and 1891–92 were about equal (9.7 and 8.8).

**Noticed afterwards, not pre-registered:** the two clear passes are Nordic countries and the two failures are German cities. In
Norway's towns the rise is as strong as in its countryside, so city against country doesn't obviously explain it.

## Victoria, Australia (prereg 05; run 2026-12-28)

Twelve yearly tables, 1884–1895, read by eye after the rules were frozen; 1,032 of 1,032 checks against printed totals pass. One deviation, D12.

**By the wave rule, Victoria can't be tested**, because the rule finds no first wave. So the main count stays at **3 of 5**.

March, April and May 1890 were each above the rule's limit. But so was every month from November 1889, a bad summer before influenza arrived. The rule joins them into one
run centred in February, and runs centred in summer are ignored. A more careful rule would have started the wave at influenza's arrival. We aren't changing it after seeing the answer.

The calendar windows, fixed in advance as the sensitivity check, do have a first wave:

| | Mar–May 1890 | Sep–Nov 1891 |
|---|---|---|
| 60+ excess per 10,000 | 33 (18 to 49) | 110 (93 to 126) |
| 60+ deaths above expected | +23% | +77% |
| infant excess per 10,000 | 31 (−33 to 89) | 72 (19 to 116) |
| infant deaths above expected | +10% | +32% |
| 20–40 excess per 10,000 | 6.3 (3.5 to 8.5) | 5.3 (3.0 to 7.3) |
| 60+ share of excess | 19% | 42% |

- **H1** ratio 3.3, met: **5 of 9** on calendar windows. **H3** met, change in share 0.01 to 0.41: 5 of 8. **H2** not met (first-wave infant excess is over 20). **H4** met.
- **H5:** over-60s went from 6.1% to 6.3% of the population between the two windows, far too little to explain it.
- **The first window is shaky.** 1889 and the summer after it were unusually deadly in Victoria before any influenza. Some of the "excess" of March to May 1890 may belong to that, and
  leaving that year in the baseline pushes the other way.
- **The 1891 wave is solid.** Under the rule (September to December) the 60+ excess is 117 per 10,000 (98 to 136), +61%. October 1891 had nearly twice the expected deaths.
- **1893:** the third run (July to September) was a children's epidemic, +146% at ages 1–4 and nothing over 20, so probably not influenza.

## New York City (prereg 06; run 2026-12-29)

426 weeks between March 1885 and December 1895, 162 of them before December 1889; 1893 is missing. Machine-read, with doubtful cells read by eye. 5,772 of 5,821 checks against
printed sums and reprints pass (99.2%), and two separate publications agree on 308 of 310 figures. One deviation, D13, logged before the run; choosing the other way changes no verdict.

**New York meets all three predictions that could be tested there.** H1 is now met in **4 of 6** places. As we wrote before the test, that isn't called "confirmed",
because we keep adding places and looking at the count. H2 is met in 1 of 5 and H3 in 5 of 6.

Waves by the rule; excess deaths per 10,000 of that age, with 95% intervals. Oldest group is 65 and over, not 60.

| | first wave, to 18 Jan 1890 (3 weeks) | Apr–May 1891 (7 weeks) | Dec 1891–Jan 1892 (5 weeks) |
|---|---|---|---|
| 65+ | 47 (36 to 57) | 128 (112 to 144) | 49 (34 to 62) |
| 65+ deaths above expected | +77% | +97% | +50% |
| 5–64 | 8.2 (7.4 to 9.1) | 6.9 (5.6 to 8.3) | 2.1 (0.9 to 3.1) |
| 5–64 deaths above expected | +100% | +38% | +16% |
| infants | 19 (−10 to 47) | 111 (64 to 151) | 19 (−15 to 52) |

| | by the rule | calendar windows | registered deaths only | both |
|---|---|---|---|---|
| **H1** ratio, needs 1.5 | 2.74, met | 2.49, met | 2.77, met | 2.28, met |
| **H2** first-wave infants, needs under 20 | 19.3, met | −28.5, met | 21.2, **not met** | −26.3, met |
| **H3** 65+ share of excess | 14% to 16%, met | 32% to 39%, met | 14% to 19%, met | 28% to 40%, met |

- **H1 is solid here.** It holds in every version, and the interval for the difference stays well above zero.
- **H2 is a hair's breadth.** 19.3 against a limit of 20, and it fails without the early tables.
- **H3 is met but not clear.** The interval for the change includes zero in every version.
- **H5:** over-65s were 2.56% of the population at the first wave and 2.53% in spring 1891, so ageing can't explain it.
- **On calendar windows**, H1 is now met in 6 of 10 places and H3 in 6 of 9.

**Noticed afterwards, not pre-registered:**

- **Much of the rise is length.** Per week, over-65s' excess was 16 per 10,000 in the first wave and 18 in spring 1891. The second wave lasted more than twice as long. What did change
  is working ages: their deaths doubled in the first wave and rose 38% in the second.
- **It is one wave, not all later ones.** In winter 1891–92 over-65s' excess was about the same as in the first wave.
- The rule also finds runs in autumn 1891, spring 1892 and spring 1895, with little or no clear excess over 65. They may not be influenza.

## Yearly ages in eight countries (prereg 04; run 2026-12-28)

**Weaker evidence, kept apart from the counts above.** Yearly deaths can't separate the waves, so this compares 1891–92 with 1889–90. No deviations.
Figures are changes in the log death rate, so +0.10 is roughly 10%. A star means larger than 95% of placebo values.

| Country | Over-60s change (Y2) | Ages 20–59 change | Tilt towards the old (Y1) |
|---|---|---|---|
| Finland | +0.114* | +0.009 | +0.106* |
| Netherlands | +0.110* | +0.036 | +0.074 |
| Belgium | +0.094* | +0.064 | +0.030 |
| France | +0.097* | +0.034 | +0.063 |
| Italy | +0.071 | +0.050 | +0.021 |
| Switzerland | −0.026 | −0.067 | +0.041 |
| England and Wales | +0.110* | +0.062 | +0.049 |
| Scotland | +0.129* | +0.070 | +0.059 |

- **Y1, the main prediction: not supported.** The tilt is above zero in 8 of 8 but clear only in Finland (1 of 8; 3 were needed). Both alternative checks agree.
- **Y2: supported, but it depends on the comparison.** Over-60s death rates rose in 7 of 8, clearly in 6. With 1890 alone as the first wave only 2 are clear and
  the verdict becomes **not supported**. 1891–92 also holds two waves against one, so a rise may only mean more influenza.
- **Without England and Wales:** the same verdicts (Y1 up in 7 of 7, clear in 1; Y2 up in 6 of 7, clear in 5).
- **False alarms:** the full rule wrongly said "supported" in 2 of 11 placebo years for Y1 and 0 of 11 for Y2. Eleven years is a thin check.
- **Don't lean on "8 of 8"** (looked at afterwards): every country with data also tilted the same way in 3 of the 11 placebo years, because neighbours share bad winters.

**In plain words:** 1891–92 was worse than 1889–90 for old people in most of these countries, but it was often worse for working-age adults too. Only Finland shows
a clear shift in *who* was at risk. Like Denmark and Norway, it is a Nordic country, a pattern we had already noticed before this test but did not predict.

## Correction: Brussels (D10)

Brussels was left out of the infant extension by a name-matching bug. It has no first wave by the rule, so 6 of 17 stands. On calendar
windows it meets the prediction, which makes that count 7 of 17 (it was 6 of 16), with first-wave excess over 20 in 7 of 17.
