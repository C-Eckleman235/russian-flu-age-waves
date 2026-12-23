# Confirmatory results (run 2026-12-22)

Frozen protocol: `prereg/01-age-shift-across-waves.md`, deviations D1–D7. Code:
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
later one (ratio 0.42), and H1, H2 and H3 are all unmet. **Nuremberg** has no 1890 table
and is non-analysable.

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

## Not done

The infant-only extension to foreign cities (D2) has not been run.
