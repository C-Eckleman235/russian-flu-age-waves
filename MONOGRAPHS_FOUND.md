# The three contemporary monographs: all located, two downloaded

Chased 2026-12-17 from the age-specific reference list in Valleron's Appendix S1. Files in `Downloaded Sources/Monographs/`.

---

## 1. Schmid (1895), *Die Influenza in der Schweiz in den Jahren 1889–1894* — **the best source found for this problem**

Free at **ZB MED**, [full chapter list](https://digital.zbmed.de/gesundheitspflege/content/structure/5718371). Friedrich Schmid directed the Swiss federal health office; the book runs 300+ pages off official cantonal reports and physician questionnaires. ZB MED splits it into per-chapter records, each with its own PDF at `https://digital.zbmed.de/gesundheitspflege/download/pdf/<id>.pdf`.

**It is organised exactly around our question.** Part A covers the 1889/90 epidemic; **Part B covers 1891–1894 with a separate "Mortalität" section per year** (1891 p.173, 1892 p.195, 1893 p.201, 1894 p.206).

The statistical plates at the back:

| Plate | Content |
|---|---|
| **Tafel XVI** | **Influenza mortality by age class** — panel A deaths from influenza, panel B deaths with influenza contributing, **rows 1889/90, 1891, 1892, 1893, 1894** |
| **Tafel XVII** | Same, split by sex |
| **Tafel XIV** | Deaths from or with influenza, 1889/90–1893/94 |
| Tafel XV | Influenza deaths in Switzerland 1889/90–1894 |
| Tafel VII | Deaths by age class |
| **Tafel XI** | **Weekly mortality in the 15 largest Swiss cities, 1889/90 and 1890/91** |
| Tafel IX / X | Main causes of death by month, nationally and for the 15 cities |
| Tafel VIII | General mortality 1888/89–1890/91 |

**Downloaded:** Chapter VIII ("Die Zahl der Influenzatodesfälle und der Einfluss der Influenzaepidemie auf die Sterblichkeit im allgemeinen", from p.99), plus Tafeln XIV and XVI.

**Chapter VIII contains numeric age tables in deaths per 10,000 inhabitants**, denominated on the 1888 Swiss census, with brackets starting "unter 1 Monat / unter 1 Jahr / 0–4 Jahre" and running up through 40–49 and higher. That is the problem's requested output unit, computed by a contemporary official who had the registers in hand. There's also a footnote explaining that the census's lowest bracket had to be rescaled to a per-year-of-age basis.

Caveat: Tafel XVI is a **graphical plate**, and its units are per-mille of the total per year of age, i.e. shares rather than population rates. The numbers behind it should come from the text chapters, not the chart.

**This is where I would start.** One official source, five waves, age-specific, already expressed per 10,000, for a whole country. Suter et al. (2024) almost certainly worked from it, so cross-checking against their paper is the obvious validation step.

---

## 2. Friedrich (1894) + **Wutzdorff (1894)** — the German Reich, two waves in one volume

*Arbeiten aus dem Kaiserlichen Gesundheitsamte* **Band 9** (1894), free from the Robert Koch Institute: [edoc.rki.de/handle/176904/6399](https://edoc.rki.de/handle/176904/6399), DOI 10.25646/6385. **Downloaded** (122 MB, 633 pages, with a text layer; PDF page = printed page + 12).

The volume holds **two** Reich-wide influenza reports, not one:
- **Friedrich, "Die Influenza-Epidemie des Winters 1889/90 im Deutschen Reiche"**, pp. 139–378. Section **III is "Einfluß von Lebensalter, Geschlecht und Beruf auf die Erkrankung an Influenza"** (p. 206).
- **Wutzdorff, "Die Influenza-Epidemie 1891/92 im Deutschen Reiche"**, from p. 414, which also has an age-class discussion (printed p. 457).

**Honest assessment: this is weaker than I hoped as a data source.** The age material is largely *narrative* — attack rates in named schools, factories, sickness funds and barracks, with figures embedded in prose rather than in clean age × time × place tables. It analyses age effects on *falling ill* more than on *dying*. Useful numeric fragments exist (p. 204 has Prussian death rates 1875–1890; p. 206 discusses death rates by age class for places over 15,000 inhabitants in Jan–Feb 1890), but I found no clean month × age × city matrix.

**So it does not replace the KGA weekly-volume OCR job.** What it does give us:
- Two waves described in identical format by the same office, excellent for wave dating and for understanding diagnostic practice.
- A pointer to **Preußische Statistik, Heft 118** for Prussian mortality — a concrete new lead.
- Sickness-fund (Krankenkassen) morbidity figures, which were on my wish list and which I'd found nothing for.

The OCR'd Fraktur may also be hiding tables my bracket-matching missed, so the age sections deserve a look at the page images before the verdict is final.

---

## 3. Bertillon (1892) — it is a chapter inside the Annuaire

"La grippe à Paris et dans quelques autres villes de France et de l'étranger en 1889–1890" is **not a standalone book**. It is a chapter in the ***Annuaire statistique de la ville de Paris pour l'année 1890*** (Imprimerie Municipale, Paris 1892), at roughly **pp. 101–132** (one citation says 97–131; some give the title as "grandes villes").

That resolves the Paris problem: **we need the 1890 Annuaire, not the daily municipal gazette.** It's listed as full view on [HathiTrust](https://catalog.hathitrust.org/Record/008420811) from Harvard and Princeton copies. **Not downloaded** — HathiTrust blocks me with a bot check, so Connor needs to pull it.

Note the title says "and some other cities of France and abroad," so this one chapter may carry several cities, and Bertillon had Paris's full age-of-death records behind him.

---

### Bertillon, now downloaded and checked

`Downloaded Sources/1890 Annual.pdf` (965 pages, with a text layer). The chapter **"La grippe à Paris en 1889–1890"** starts at printed p.101 (PDF p.148), and it's richer than the citation suggested:

- **Printed p.103 — weekly deaths for St Petersburg, Berlin, Vienna and Paris side by side.** That's a weekly series for **St Petersburg**, the one city we had nothing for.
- Printed p.104 — Paris deaths with "décès attribuables à la grippe" computed by subtracting a normal year, i.e. excess mortality by subtraction, done in 1892.
- **Printed pp.112–115 — mortality at each age during the epidemic versus a normal period, and deaths per 1,000 living at each age, by sex.** Bertillon's own words: *"Calculons la mortalité à chaque âge: 1º Pendant la période épidémique; 2º Pendant la période normale. La différence des deux mortalités indiquera le danger à chaque âge de mourir de la grippe."*
- His conclusions: almost no effect under 15; weak from 15–20; **from 20 upward mortality doubled or more at every age**; women less affected than men.

So Paris has age-specific excess for the first wave, in the right units, plus a usable denominator from the 1891 census. First wave only, as expected.

## Revised picture

| Source | Waves | Age detail | Status |
|---|---|---|---|
| Hanlon, London | all | 6 brackets, **weekly** | downloaded, verified |
| **Schmid, Switzerland** | **all five** | **by age class, per 10,000** | **downloaded (part)** |
| KGA weekly volumes | all | 10 brackets, monthly | indexed, needs OCR |
| Friedrich + Wutzdorff, Germany | 1889/90 + 1891/92 | narrative, some figures | downloaded |
| Bertillon, Paris | 1889–90 only | unknown, likely good | **Connor to fetch** |
| Valleron S1, 96 cities | wave 1 only | none | downloaded |

Two countries (England, Switzerland) now have age-specific multi-wave data in hand with no OCR required at all.

---

## 2026-12-18 — Staub's repository is public; everything we asked for is in it

`github.com/kasparstaub/RussianfluSwitzerland` now returns 200 and
`"private": false`. He replied that he hadn't realised it was private.

Downloaded to `Downloaded Sources/staub_repo/`. All three items from the email
are there, plus the full R code for every figure and table.

### The one that matters: `data_raw/AlterStädteV2.xlsx`

**Weekly deaths by age group and sex, 1890–1894, with denominators.** 3,654
rows: `Year, StartWeek, EndWeek, WeekNr, Sex, Agegroup, RespiratoryInfluenza,
Overall, GroupPopulation, RespiratoryInfluenza1000, Overall1000`.

- 52–53 weeks for each of 1890, 1891, 1892, 1893, 1894
- age groups 0-1, 1-4, 5-19, 20-39, 40-59, 60-79, 80+
- males and females separately
- `Overall` is all-cause; `RespiratoryInfluenza` is the cause subset, which
  gives us a diagnostic-drift control for free
- pooled across the 15 cities, not per city

**So Switzerland can test the wave shift after all.** Their paper says the Swiss
data cannot settle the multi-wave question, but that is about the *epidemic*
waves being quiet in Switzerland after 1890, not about the data being absent.
The age-stratified weekly series runs through 1894.

One gap: the series begins with the week of 29 Dec 1889 – 4 Jan 1890, so the
front edge of the first wave (Dec 1889) is not covered. First-wave estimates
will be a partial-wave undercount, and must be reported as such.

### The age groups collapse onto London's exactly

| London (Hanlon) | Switzerland | Germany (KGA) |
|---|---|---|
| 0–1 | 0-1 | 0–1 (ehel + unehel) |
| 1–5 | 1-4 | 1–5 (ehel + unehel) |
| 5–20 | 5-19 | 5–10 + 10–15 + 15–20 |
| 20–40 | 20-39 | 20–30 + 30–40 |
| 40–60 | 40-59 | 40–60 |
| 60+ | 60-79 + 80+ | 60–80 + 80+ |

Three independent sources, one harmonised schema, no interpolation anywhere.

### The rest

| file | what |
|---|---|
| `MonthsDeathsExcess18841894.xlsx` | monthly deaths 1884–1894, 15 named cities + "All cities" + "Schweiz" — the excess-model input |
| `PopulationCitiesAgeGroups.xlsx` | denominators by age group, 1888–1894 |
| `WochenStädteDemographics.xlsx` | weekly city demographics |
| `WeeksCitiesRepiratoryInfluenzaOverallDeathsFromJanuary1890.xlsx` | weekly respiratory/influenza/all-cause by city |
| `R/Figure5.R` | the age-stratified figure's code — the method we are replicating |
| `R/Table1.R`, `R/Table2.R` | the published estimates to reproduce against |

Replication now needs no transcription at all. Schmid and the Federal Health
Office bulletins are no longer on the critical path, though he did not answer
where the bulletins are digitised.
