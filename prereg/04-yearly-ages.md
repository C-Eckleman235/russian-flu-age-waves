# Prereg 04: yearly deaths by age in eight countries

**Data covered:** Human Mortality Database (HMD), yearly deaths and person-years by age, for Finland, the Netherlands, Belgium, France,
Italy, Switzerland, England and Wales, and Scotland.
**In short:** these countries have no table of deaths by age and month, so waves can't be separated. We ask a blunter question: between
1889–90 and 1891–92, did deaths tilt towards over-60s? **This is weaker evidence than preregs 01 and 03 and is never added to their counts.**

## 1. What we had seen when this was written

- All our results so far. London, the Nordic countries and Ireland's influenza certificates suggested a tilt towards the old after the first wave; Munich and Dresden didn't.
- Yearly deaths by age for **Norway and Denmark, 1835–1913**. The method was chosen on these, so they are a check and never counted.
- Yearly figures for London (inside England and Wales), and first-wave figures for Paris and for Swiss cities.
- HMD population by age for Switzerland, the Netherlands, and England and Wales, but not deaths.
- **Not seen:** HMD deaths by age for any of the eight countries. We know from general reading that Britain's 1891 and 1892 waves killed more people than its first.

**Left out:** Sweden, whose daily records we hope to test properly; Iceland, which is too small.

## 2. Measures

For ages 60 and over, and 20 to 59, separately:

1. Take the log death rate for each year. Fit a straight line to 1879–1888 and extend it.
2. A year's excess is its log rate minus that line.
3. **Change** = average excess in 1891 and 1892, minus average excess in 1889 and 1890.

Two-year averages are used because the first wave straddles New Year 1890.

- **Over-60s change:** the change for ages 60 and over.
- **Tilt:** the over-60s change minus the change for ages 20–59. Above zero means the old fared worse relative to working-age adults.

## 3. Predictions

- **Y1 (main):** the tilt is above zero.
- **Y2:** the over-60s change is above zero.

Each is judged separately, across the eight countries:

| Verdict | Rule |
|---|---|
| Supported | above zero in at least 6 of 8 **and** clear in at least 3 of 8 |
| Points the other way | above zero in 2 or fewer |
| Not supported | anything else |

**Clear** means larger than 95% of the placebo values below.

## 4. Placebos: how often would this happen without a pandemic?

The same sums are run pretending the pandemic fell in other years, for every window from 1850 to 1913 that doesn't touch 1889–1895 (or, for France, the war
years 1870–71). All countries' placebo values are pooled to set the 95% line. Finland, Italy and Switzerland start in the 1870s, so
they add few and borrow the line from the others.

We also apply the whole rule to each placebo year that has at least 60% of the countries, and report how often it says "supported". That is the
honest false-alarm rate, because it allows for neighbouring countries having the same bad winters.

## 5. Checks reported alongside

1. A flat 1884–1888 baseline instead of the line.
2. 1890 alone as the first wave.

They don't change the verdict. If either would, we say so next to it.

## 6. What this can't show

- 1891 and 1892 hold two waves and 1889–90 only one, so Y2 can come out positive just because more influenza circulated. Y1 is less exposed to that, but
  not immune.
- Anything else that killed old or working-age people in those years counts too.
- England and Wales includes London, where the idea came from. We report both counts without it as well.
- A fall in deaths among people aged 20–59 would raise the tilt by itself, so both parts are shown.
- The method has never been tried on a country known to have had **no** shift. The placebos are the substitute.

## 7. How the method was chosen

On Norway and Denmark only. The first idea, the worst later year minus 1890, was above zero in 61–65% of placebo years, so it leaned
towards our prediction. The two-year averages are above zero in about half.

## 8. Code and reporting

`yearly_test.py`, frozen with this file. HMD's files aren't redistributed; the results are. They go in RESULTS.md whichever way they fall.
