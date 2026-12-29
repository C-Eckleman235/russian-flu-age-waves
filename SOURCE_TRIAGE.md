# Russian flu (1889–94): source triage

Big-picture triage only, from web searches on 2026-12-17. No pages were opened or test-OCR'd. "Unverified" means the series exists, but its age or time breakdown for 1889–94 hasn't been checked.

**Effort tiers**
- **A: already structured.** CSV, a database, or a searchable index.
- **B: digitized, printed tables.** Easy to OCR, and row and column totals let us check the OCR.
- **C: pain in the rear.** Handwritten registers, image-only scans with no index, paywalled, or not found online.

## Tier A: already structured

| Source                                                                                                                                                          | Place                                      | Time × age granularity                                 | Notes                                                                                                                                                                                                      |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------ | ------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Hanlon, *Weekly Mortality by Cause of Death in London, 1870–1939* (UK Data Service, [10.5255/UKDA-SN-855064](https://reshare.ukdataservice.ac.uk/855064/))      | London                                     | Weekly × age groups × cause                            | **Biggest find.** Open data, keyed from the Registrar General's weekly returns. Age bands change over the period, so check that 1886–95 is consistent. This probably makes London solved on the data side. |
| PandemiX Danish burials ([GitHub](https://github.com/PandemiXcenter/SignatureFeatures19thCentury))                                                              | Denmark                                    | Daily × 5-year age × county                            | Already listed on the problem page. Code included.                                                                                                                                                         |
| Human Mortality Database ([mortality.org](https://mortality.org/Data/DataAvailability))                                                                         | ~10 European countries with 19th-c. series | **Annual** × single year of age                        | Too coarse to separate waves inside a year, but good for baselines and for population denominators. Each country's start year is unverified.                                                               |
| Stockholm Rotemansarkivet ([SwedPop](https://www.umu.se/en/news/new-data-available-for-research-in-swedpop_11892881))                                           | Stockholm                                  | Individual deaths, exact dates and birth dates         | A population register (1878–1926), so the population counts are built in. Research download through SwedPop. Strong candidate for the birth-year analysis.                                                 |
| SEDD ([Lund](https://www.lusem.lu.se/organisation/research-centres/centre-economic-demography/cedpop-databases-ced/scanian-economic-demographic-database-sedd)) | 5 Scanian parishes + Landskrona            | Individual-level, with cause of death                  | Small population (thin counts), but fully linked life courses. Free before 1915 via SwedPop.                                                                                                               |
| Sveriges dödbok / SCB deaths 1860–1949                                                                                                                          | All of Sweden                              | Individual: death date and birth date                  | Coverage dates differ between versions (1860–2016/17). Dödbok is a paid product, so bulk access is unclear.                                                                                                |
| Dutch civil death certificates (OpenArchieven / WieWasWie / LINKS)                                                                                              | Netherlands (coverage varies by province)  | Individual: date and age                               | OpenArchieven has an API plus CSV/JSON downloads, and some datasets are CC0. How complete 1889–94 is varies by archive, unverified.                                                                        |
| irishgenealogy.ie civil deaths                                                                                                                                  | All of Ireland                             | Individual, age at death                               | Free, images 1871–1969. The index has age, but bulk export is unclear and probably needs scraping.                                                                                                         |
| FreeBMD death index                                                                                                                                             | England & Wales                            | **Quarterly** × individual age × registration district | Age at death is in the index from 1866. Quarterly is coarse but national. Bulk access unverified.                                                                                                          |
| HisKi ([hiski.genealogia.fi](https://hiski.genealogia.fi/historia/en/ohjeet.htm))                                                                               | Finland (parish by parish)                 | Individual burials with age                            | Transcribed, but searched one parish at a time. Pre-1900 coverage is reportedly good.                                                                                                                      |

## Tier B: digitized printed tables (OCR job)

| Source                                                                                                                                                            | Place                                                                                         | Granularity                                    | Notes                                                                                                                                              |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- | ---------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| ISTAT *Statistica delle cause di morte* 1890/91 onward ([ebiblio.istat.it](https://ebiblio.istat.it/digibib/Cause%20di%20morte/TO00203643StatCausemorti1890.pdf)) | Italy, whole kingdom from 1887                                                                | Cause × age; monthly breakdown **unverified**  | Free PDFs, with *Movimento dello stato civile* volumes next to them. Some volumes already have an OCR layer.                                       |
| Statistisches Jahrbuch der Stadt Berlin ([ZLB](https://digital.zlb.de/))                                                                                          | Berlin                                                                                        | Annual tables; month × age unverified          | Public domain, IIIF viewer.                                                                                                                        |
| Statistisches Jahrbuch der Stadt Wien ([Wienbibliothek](https://www.digital.wienbibliothek.at/))                                                                  | Vienna                                                                                        | Has death-by-month tables; age unverified      | ⚠ The city's boundaries expanded in 1890–92 ("Groß-Wien"), so before/after counts don't line up.                                                   |
| Preußische Statistik, deaths by cause and age class (BSB/DDB; [1889 volume](https://www.deutsche-digitale-bibliothek.de/))                                        | Prussia                                                                                       | Annual × age class × cause                     | 1889 found; 1890–94 likely but not confirmed. Annual only.                                                                                         |
| *Veröffentlichungen des Kaiserlichen Gesundheitsamtes* ([HathiTrust](https://catalog.hathitrust.org/Record/010995006))                                            | ~200+ German cities                                                                           | **Weekly** city deaths (age detail unverified) | Could be the richest multi-city weekly source. Full view confirmed only for 1891, 1893, 1903; the other years need hunting at BSB or Google Books. |
| Baden / Zürich *Bewegung der Bevölkerung* 1890 (BLB Karlsruhe, ZB Zürich)                                                                                         | Baden; Canton Zürich                                                                          | Annual; Zürich has month- and age-based tables | Zürich overlaps the Swiss study, so it's a free cross-check.                                                                                       |
| Norway *Sundhedstilstanden og medicinalforholdene* 1890 onward ([SSB NOS](https://www.ssb.no/a/histstat/nos/nos_iii_162.pdf))                                     | Norway + Kristiania section                                                                   | Unverified                                     | Free PDFs from Statistics Norway.                                                                                                                  |
| Finnish official population statistics 1890 ([otos.stat.fi](https://otos.stat.fi/))                                                                               | Finland                                                                                       | Annual × age × cause                           | Scanned.                                                                                                                                           |
| Wellcome MOH reports ([London's Pulse](https://wellcomelibrary.org/moh/))                                                                                         | London boroughs (e.g., St Pancras has weekly influenza + respiratory + total deaths for 1890) | Weekly/quarterly, often by age                 | Already OCR'd text, but laid out differently by each borough. Hanlon's dataset makes most of these redundant except for sub-London detail.         |
| Scottish MOH reports ([ScotlandsPlaces](https://scotlandsplaces.gov.uk/digital-volumes/official-reports/medical-officer-health-reports))                          | Scottish counties/burghs, 1891 onward                                                         | Varies                                         | Incomplete set.                                                                                                                                    |
| Parsons, LGB *Report on the Influenza Epidemic of 1889–90* ([Wellcome](https://wellcomecollection.org/works/qvgdv4sv)) + Parsons' 1891–92 follow-up               | England, many towns                                                                           | Mixed                                          | Good for dating waves town by town.                                                                                                                |
| Turquan, "Statistique des épidémies de grippe de 1890 et 1892 en France" (JSFS 1893, [Numdam](https://numdam.org/item/JSFS_1893__34__60_0/))                      | France / Paris                                                                                | Secondary, but tabulated by contemporaries     | Covers **two waves** (1890 vs 1892), directly on point. OCR'd on Numdam already.                                                                   |

## Update 2026-12-17: German and Paris weekly hunt

**German KGA *Veröffentlichungen* → FOUND, free, Tier B.**
- BSB/MDZ digitized the whole run (1877–1918) as free public-domain volumes. Each year is split into half-year volumes a and b. ZDB record: [2959480-7](https://zdb-katalog.de/title.xhtml?idn=1176573608).
- Volume IDs (`https://www.digitale-sammlungen.de/en/view/<id>`):
  - 1888: 12,a `bsb11465139`, 12,b `bsb11465140`
  - 1889: 13,a `bsb11465141`, 13,b `bsb11465142`, Erg.-H. `bsb11465143`
  - 1890: 14,a `bsb11465144`, 14,b `bsb11465145`
  - 1891: 15,a `bsb11465146`, 15,b `bsb11465147`
  - 1892: 16,a `bsb11465148`, 16,b `bsb11465149`
  - 1893: 17,a `bsb11465150`, 17,b `bsb11465151`
  - 1894: 18,a `bsb11465154`, 18,b `bsb11465155`
  - 1895: 19,a `bsb11465156`, 19,b `bsb11465157`
  - 1896–99: `bsb11787801`/`802`/`803`/`804`, `bsb11851613`/`614`, `bsb12020168`/`169`
  - 1886–87 (baseline years) are also there.
- Machine access: IIIF manifest at `https://api.digitale-sammlungen.de/iiif/presentation/v2/<id>/manifest`, and per-page hOCR at `https://api.digitale-sammlungen.de/ocr/<id>/<page>`. 1890a has 426 pages.
- What the weekly table holds: "Sterblichkeit in deutschen Städten mit 40 000 und mehr Einwohnern," issued every Tuesday (1890a p. 20 = week 52 of 1889). Per city it gives population, live births, stillbirths, **total deaths, deaths aged 0–1**, the annualized death rate per 1000 with a comparison to earlier years, and deaths by cause, **including acute respiratory disease**. A second table covers foreign cities: Amsterdam, Brünn, Vienna, Budapest, Paris, London, Stockholm, St Petersburg, and others.
- **Limitation:** the only age split is infants vs. total. This is excellent for **dating waves and measuring respiratory and all-cause excess across ~60+ cities**, but it can't answer the adult age-shift question by itself. Worth checking: the supplement *Medizinal-statistische Mitteilungen aus dem KGA* and the annual summaries may have fuller age breakdowns.
- OCR: BSB's existing hOCR is fine for prose, but the tables come out with merged columns, so they need re-OCR with a table-aware model. The printed totals give us a check on every row.

**Paris → partly found, access blocked for me.**
- I found no standalone digitized run of the *Bulletin hebdomadaire*. The weekly "Statistique municipale" figures also appeared inside the ***Bulletin municipal officiel de la Ville de Paris*** on Gallica (record cb343512457). The 30 Jan 1890 issue gives total deaths for week 4 of 1890, so I know the weekly numbers are there. Whether they're broken down by age is unverified.
- The *Annuaire statistique de la ville de Paris* for 1890 (11e année) is listed as full view on [HathiTrust](https://catalog.hathitrust.org/Record/008420811), from Harvard and Princeton copies. Annual, but likely has age and month tables.
- **Gallica and HathiTrust both sit behind a bot check**, so their files have to be downloaded by hand.
- Fallback: Turquan's JSFS articles (1891, 1893, on Numdam, no barrier) reprint the Paris weekly totals.

## Update 2: what the downloaded files show (2026-12-17)

Files in `Russian Flu/Downloaded Sources/`. Checked with pdftotext; no re-OCR yet.

### German KGA — better than I thought: monthly deaths BY AGE CLASS
`chi-79200998-1797544048.txt` is the HathiTrust/Google plain text of the **1891 volume** (Chicago copy, chi.79200998), 215k lines. Its annual tables cover 1890.

Three table types, all in one series:
1. **Weekly, German cities ≥40,000** — total deaths, deaths 0–1, death rate, and ~14 causes including acute respiratory disease. Age split is infants only.
2. **Weekly, larger foreign cities** — the same columns for Vienna, Budapest, Brussels, Amsterdam, Stockholm, Christiania, Copenhagen, St Petersburg, Warsaw, Paris, London and others. **This gets us weekly Paris and London without touching Gallica.**
3. **"Geburts- und Sterblichkeits-Verhältnisse der Städte …"** — the find. **Deaths by month × age class** for major cities, several tables per volume. In the 1891 volume: Berlin, Munich, Dresden, Breslau, Aachen, London, Moscow, Vienna, and more.
   - Brackets for Aachen/London/Moscow 1890: **0–1, 1–5, 5–20, 20–40, 40–60, 60+**.
   - Vienna is finer: **0–1, 1–5, 5–10, 10–15, 15–20, …**
   - Compiled from each city's own municipal statistical office, with the source named per city (e.g. London's from the *Annual summary of births, deaths and causes of death in London and other great towns*).
   - Monthly resolution is coarser than weekly, but it is enough to separate the 1890, 1891–92 and 1893–94 waves, and it has the adult brackets the weekly tables lack.

**This makes the KGA series the backbone candidate**: one free source, consistent format, giving wave dating across 60+ cities plus monthly age-specific deaths for a dozen large ones, over every year 1886–1899.

Next check: do the 1890, 1892, 1893 and 1894 volumes carry the same monthly-by-age tables, and for which cities? Each volume's annual tables cover the previous year, so 1889 data sits in the 1890 volume.

### HathiTrust Annuaire (Paris) — annual, very fine age detail
`hvd-32044105540959-1797543944.pdf`, 685 pages, the **1880** volume (Harvard copy). Confirms the series format:
- **Deaths by single year of age, 0 to 100**, split by sex and by born-in-Paris vs. born-elsewhere.
- Census population by age, so denominators are in the same volume.
- Deaths by arrondissement and age series, and deaths by occupation × age group.
- Weekly series exist but are **by cause, not by age** (in the Montsouris observatory section).
- I did not find an age × month or age × week table. **So the Annuaire gives superb annual age detail but probably can't separate waves within a year.** The 1890–94 volumes need checking: a pandemic year may have prompted a special table.
- The 1890–94 volumes should be reachable on HathiTrust the same way.

### Paris BMO — wrong issue, and the weekly stats are not daily
`Bulletin_municipal_officiel_…bpt6k6463223f.pdf` is **6 January 1890**, 10 pages, with a usable Gallica text layer. It is almost entirely city-council proceedings; its only "état statistique mensuel" is about municipal night shelters. **No mortality statistics in this issue.** The BMO is a daily paper, so the weekly mortality section runs in one weekday's issue. A search result put week 4's deaths in the 30 January 1890 issue, which was a Thursday — worth testing before downloading a week's worth again.

### OCR quality, measured
- **Prose** comes out fine in all three (German Fraktur included, with the usual ſ/f and k/ß confusions).
- **Tables are destroyed in all three.** Columns get reordered, so numbers end up detached from their rows: the Annuaire prints "De 22 à 23 | 65 153 256 473 35" with the columns shuffled. Google's and Gallica's OCR both do this.
- So: **every numeric table needs re-OCR from page images with a layout-aware model.** Working from BSB's IIIF images is better than scraping existing text. The printed row and column totals give us a per-page check.

## Update 3: German sweep done (2026-12-17)

Swept all 22 BSB volumes (1886–1896). Full results in `KGA_AGE_TABLE_INDEX.md` and `kga_age_tables.json`; scripts are `kga_sweep.py` and `kga_refine.py`.

- **35 monthly × age-class tables, data years 1885–1895.** Four baseline years plus every wave.
- **Brackets are consistent from data year 1889 onward:** 0–1, 1–5, 5–10, 10–15, 15–20, 20–30, 30–40, 40–60, 60–80, 80+. Ten brackets, stable across the whole pandemic. Earlier (baseline) years are coarser but can be harmonized.
- Volume year N holds data for year N−1 (checked on four volumes).
- BSB exposes a per-volume IIIF Content Search endpoint, so indexing cost ~130 requests rather than ~9,000.
- Not verified: which cities each table covers. The sweep's city extraction is unreliable and needs page images to confirm.

**Verdict: the German series is the backbone.** Monthly, age-specific, multi-city, multi-wave, free, consistent brackets. Its weakness is monthly rather than weekly resolution — which the same series' weekly tables fix for wave dating, though those lack adult age detail.

## Update 4: Hanlon and Valleron (2026-12-17)

### Hanlon — downloaded, verified, excellent. See `HANLON_FIRST_LOOK.md`.
Open with no registration; 48 MB Stata file now in `Downloaded Sources/`. **Weekly deaths by cause and age, no gaps 1884–1896**, brackets 0–1, 1–5, 5–20, 20–40, 40–60, 60+, plus 24 cause categories including influenza, pneumonia, bronchitis and all-causes.

A first pass shows the 60+ share of influenza-coded deaths roughly doubling from the 1889–90 wave (24%) to later waves (43–50%), with 20–40 falling from 26% to 11%; the all-cause series moves the same way more weakly. **Shares, not excess rates — no denominators or baselines yet, and 1890 cause-coding is unreliable.** Suggestive, not an answer.

Also: in London the first wave was not the deadliest. January 1892 and March 1895 both exceed January 1890 on all-cause deaths.

**Recommendation: make London the pilot.** Build the full excess-mortality pipeline here, where no OCR is needed, then port the method to the OCR'd continental sources.

### Valleron — the datasets exist and are named, but I could not fetch them
[PNAS 2010, PMC2889325](https://pmc.ncbi.nlm.nih.gov/articles/PMC2889325). Confirmed from the paper:
- **Dataset S1** (`1000886107_sd01.xls`, ~121 KB): the weekly all-cause mortality series for the 96 cities. They started from **172** cities in Europe and the US and kept the 96 with population over 35,000 and a single clear peak.
- **Dataset S2** (`1000886107_sd02.xls`, ~110 KB): clinical attack rates for the 408 administrative units — **331 of them Switzerland, 52 Germany, 31 from 13 other countries**.
- **Appendix S1** (`1000886107_stxt01.doc`, ~2.8 MB): section 1 is the data-sources description. This is the document that would tell us which government reports and journals each city's series came from — potentially a ready-made bibliography of exactly the archives we're hunting.
- Case fatality came from French, British and German army statistics plus a survey of seven Swiss cities; a German survey covered 16,000 physicians at a 21% response rate.
- **No age breakdown anywhere in the paper.** So Valleron is a wave-dating and source-discovery resource, not an age-structure one.
- Corresponding author: Alain-Jacques Valleron, INSERM U707 / UPMC.

**Blocked:** the files sit behind Cloudflare at both PMC and pnas.org. **They have to be downloaded by hand** from the Supplementary Materials section of the PMC page; they're small. Appendix S1 is the high-value one.

## Update 5: the three monographs (2026-12-17) — see `MONOGRAPHS_FOUND.md`

- **Schmid 1895 (Switzerland): the best source yet.** Free at ZB MED, chapter by chapter. Organised around our exact question: Part B gives a separate mortality section for each of 1891, 1892, 1893, 1894, and the plates include influenza mortality by age class with one row per wave (Tafel XVI), the same split by sex (XVII), and weekly mortality for the 15 largest Swiss cities (XI). Chapter VIII, downloaded, has **numeric age tables in deaths per 10,000 inhabitants** off the 1888 census — the problem's requested unit, computed by a contemporary official.
- **Friedrich + Wutzdorff 1894 (German Reich): weaker than hoped, still useful.** One free RKI volume holds Reich-wide reports on *both* the 1889/90 and 1891/92 epidemics. But the age material is largely narrative and focuses on illness rather than death. **It does not replace the KGA OCR job.** It does yield sickness-fund morbidity data and a pointer to *Preußische Statistik* Heft 118.
- **Bertillon 1892 (Paris): located, and it settles the Paris question.** It is a chapter (~pp. 101–132) inside the *Annuaire statistique de la ville de Paris pour l'année 1890*, so **we need the 1890 Annuaire, not the daily gazette.** Full view on HathiTrust, download by hand.

**Net effect: England and Switzerland both now have age-specific, multi-wave data in hand with no OCR needed.** That is enough to build and test the method on two countries before committing to any transcription work.

## Update 6: what a KGA page actually contains (2026-12-17)

Fetched the page images and read one properly (vol. 15,a, canvas 296, printed p. 276, data
year 1890). The series is better than the index suggested:

- **Four cities per spread** — this one carries Berlin, Munich, Dresden and Hamburg, each as
  twelve monthly rows plus a printed annual total row.
- **Twelve numeric age columns**, not ten: the 0–1 and 1–5 brackets are each split into
  *ehelich* and *unehelich* (legitimate / illegitimate), which is a free socioeconomic axis.
- **The population is printed in the left margin of every city block.** We do not need to
  interpolate census denominators for these cities — the source states the figure it used.
- **Births, stillbirths and deaths by sex** come along in the same table.
- Footnotes carry contemporary influenza case counts ("90 Fälle von Influenza").

**Better still: the monthly death-rate column lets us recover a monthly population series.**
The monthly rates are annualised against month-specific interpolated populations that are
not printed, so inverting them recovers the city's population month by month — for Berlin
1890, a smooth climb from 1,531,657 in January to 1,579,983 in December. That is a finer
denominator than anything Suter et al. had, taken from the same page as the numerator.

**And the tables self-validate.** Four independent checks (sex split, age columns to total,
twelve months to the annual row, rate against population) all reconcile exactly. Two of
them cross, so a bad cell can be localised to the intersection of a failing row and a
failing column. The harness in `ocr_harness/` does this, and on the first page it found a
typesetting error in the 1891 original — see `ERRATA.md`.

## Tier C: harder, or not found online yet

| Source | Place | Why it's hard |
|---|---|---|
| Paris *Bulletin hebdomadaire de statistique municipale* (Bertillon) | Paris | Weekly by age and cause would be ideal, but I didn't find a Gallica run in search. Needs a direct BnF/Gallica catalogue check. The *Annuaire statistique de la ville de Paris* is the fallback. |
| Brussels, Janssens' weekly bulletins | Brussels | A quarterly *Résumé* series turned up at [ZB MED](https://digital.zbmed.de/gesundheitspflege/periodical/structure/6046379); the 1889–94 run is unverified. Janssens also wrote an 1892 influenza report (Wellcome). |
| Registrar General *Weekly Returns* (28 English towns; Scotland's 8 principal towns; Dublin) | UK & Ireland | Original scans not found online. Scottish weeklies sit in closed stores at Wellcome. BMJ/Lancet weekly summaries are a partial substitute and are digitized. |
| Amsterdam *Statistisch jaarboek* / *Jaarverslag der sterfte* | Amsterdam | Not found on Delpher. Probably the Stadsarchief. |
| Copenhagen city archives (individual deaths) | Copenhagen | Digitized for 1916–22; 1889–94 status unknown. Denmark is partly covered by PandemiX anyway. |
| Norway church books (Digitalarkivet) | Norway | Burial registers are scanned but mostly not transcribed for 1890, so this would be handwriting recognition. The 1891 census **is** transcribed (denominators). |
| St Petersburg / Russian Empire | Russia | Where the pandemic took off. Livonia has a published age-specific estimate (cited only via Wikipedia so far, needs the original). Cyrillic, scattered sources. |
| Budapest, Prague, Barcelona, Lisbon, other Spanish cities | — | Nothing turned up in English-language search. Needs local-language searching. |
| Sickness-fund (Krankenkassen), friendly-society, and army morbidity | Germany, UK, France | German army data exist (Sanitätsbericht; Valleron 2010 used French, British and German army data). Civilian sickness-fund data by age not found. Munich has a contemporary 22,972-case age breakdown (via Leichtenstern). |

## Compiled datasets worth asking for

- **Valleron et al. 2010, PNAS** ([PMC2889325](https://pmc.ncbi.nlm.nih.gov/articles/PMC2889325)): weekly all-cause mortality for **96 European and American cities**, plus attack rates for 408 places in 14 countries. If Appendix S1 lists the sources, or the authors kept the data, that's a ready-made wave-dating backbone.
- **French team's *Vaccine* 2011 supplement paper**: age distribution of cases and deaths from 5 European countries + the US. Need to find which countries and which sources.
- **Ramiro et al. 2018 (Madrid)** and **Suter et al. 2024 (Switzerland)**: check their supplements for the raw series.

## Denominators

Censuses near the pandemic, **from memory, unverified**: Germany and Austria Dec 1890; UK, Norway and France 1891; Denmark and Sweden 1890; Netherlands 1889; Switzerland 1888; Belgium 1890; Spain 1887; Italy 1881 and 1901 (no 1891 census). Population registers (Stockholm, SEDD, Dutch HSN/LINKS) avoid the problem altogether.

## First impressions

1. **Low effort, high payoff:** Hanlon London (A), Turquan France (B, already OCR'd), ISTAT Italy (B), and the Valleron appendix. These give 3+ countries with two or more waves each without much OCR.
2. **Best for the birth-year question:** Stockholm Rotemansarkivet, SEDD, and Dutch civil certificates, since individual birth dates allow birth-cohort analysis.
3. **Highest value if found:** the German weekly city series (KGA *Veröffentlichungen*) and the Paris weekly bulletins. Both are weekly and cover many cities, and both need archive-catalogue digging rather than web search.

---

## Update 7 (2026-12-18): the rest of Tier A, and Denmark is the big one

### PandemiX Denmark — the best unexploited source in the whole triage

`github.com/PandemiXcenter/SignatureFeatures19thCentury`, public, free.
`Data/DataCollection_EntireCountry_1810-01-01_1915-01-01.csv` is **daily deaths
by five-year age group and by sex for all of Denmark, 1810–1915**:

```
Date,Stillborn,0,1-4,5-9,10-14,15-19,20-24,25-29,30-34,35-39,
40-44,45-49,50-54,55-59,60-64,65-69,70-74,75-79,80+,No age,Total,Male,Female
```

Checked for 1884–1896:

| check | result |
|---|---|
| days present | **4,749 of 4,749** — no gaps |
| days with zero deaths | 0 |
| ages + "No age" + Stillborn = Total | **exact, 548,631 = 548,631** |
| Male + Female = Total | **exact** |

Stillbirths are inside `Total` and must be removed; "No age" runs about 4.6 %
and has to be handled explicitly.

**The age groups collapse onto our schema exactly**, making this the fourth
independent source to do so: 0 → 0–1; 1-4 → 1–5; 5-9+10-14+15-19 → 5–20;
20-24…35-39 → 20–40; 40-44…55-59 → 40–60; 60-64…80+ → 60+.

And it comes in three geographies, all daily, all reconciling exactly:

| file set | what |
|---|---|
| `DataCollection_EntireCountry…` | whole country |
| `MortalityCollections/370922_Staden København…` | **Copenhagen city** — 16.5 deaths/day in the window, 19.1 per 1,000 in 1890 against the 312,859 census, which is a sane city rate |
| `MortalityCollections/<id>_<name> Amt…` | 22 counties separately |

So Copenhagen joins Berlin, Hamburg and the rest as a *city*, and Denmark
joins Switzerland as a *country*. Daily resolution is finer than anything else
we have; it will be aggregated to weeks for consistency with the
pre-registered wave rule.

**The one gap: age denominators.** `Data/AmtPopulation.xlsx` gives county
census populations for 1801–1916 but **not by age**. Routes, easiest first:

1. **HMD** ([mortality.org](https://mortality.org/Data/DataAvailability)) —
   Denmark runs from 1835, annual by single year of age. Needs a **free
   account**, which is a two-minute job and the only blocker.
2. Danmarks Statistik's *Statistisk Tabelværk* census age tables (1880, 1890,
   1901), printed, would need OCR.
3. Dansk Demografisk Database / Link Lives transcribed censuses.

**What was looked at, for the record:** row counts, date coverage, the
arithmetic reconciliations above, and all-age annual totals. No age-specific
excess has been computed, consistent with the declaration in
[prereg/01](prereg/01-age-shift-across-waves.md).

### The rest of Tier A: applications and scraping, not afternoon work

| source | verdict |
|---|---|
| **HMD** | Reachable (200), free, but **annual** — baselines and denominators only, never wave separation. Needs an account. |
| **Stockholm Rotemansarkivet** | Individual deaths with exact dates *and* birth dates — the ideal birth-cohort source — but access is a research application through SwedPop. Worth starting now precisely because it is slow. |
| **SEDD (Scania)** | Same application route; five parishes plus Landskrona, so counts will be thin for a wave-by-wave age split. |
| **Sveriges dödbok** | Paid product; bulk access unclear. Deprioritised. |
| **Dutch civil deaths (OpenArchieven)** | The API answers but rejects an empty `archive` parameter, so a bulk pull means enumerating archives and paging per archive. CBS's OData endpoint responds (200) but its own series do not reach the 1890s at monthly resolution. Real scraping work for a result Denmark already gives more cleanly. |
| **irishgenealogy.ie** | Free and indexed with age at death, but no bulk export — scraping, and the index would need aggregating by registration quarter. |
| **FreeBMD** | **Quarterly** at best, and bulk access unverified. Too coarse for a six-week wave. |
| **HisKi (Finland)** | Transcribed but searched one parish at a time; national coverage would mean hundreds of queries. |

Nothing else in Tier A is cheap. **Denmark is the whole return on this sweep,
and it is a large one** — a fourth population, finer than any other, free, with
only a free account standing between us and its denominators.

### Does Pedersen et al. (2025) already do this for Denmark? No — it is the complement

[doi:10.1093/aje/kwae187](https://doi.org/10.1093/aje/kwae187). They built the
dataset and catalogued 418 Danish mortality crises from 1810–1915, clustering
each crisis's age pattern. Overlap is real but narrow, and the differences are
the interesting part:

| | Pedersen et al. | ours |
|---|---|---|
| unit | a *crisis* passing z > 3 | excess in a pre-specified window |
| age bands | 0+stillborn, 1–14, 15–39, 40–60, 60+ | 0–1, 1–5, 5–20, 20–40, 40–60, 60+ |
| metric | share of excess, % above baseline | **rate per 10,000 living** |
| first wave 1889–90 | **no crisis found** | estimated regardless |
| 1893–94 | not mentioned | W4 |
| waves compared? | **no** | that is the question |

Their key sentence: *"Our method did not reveal major excess mortality during
the first 2 waves in winter 1889/90 and summer 1891."* A crisis detector cannot
distinguish "mild wave" from "no wave", and a mild first wave is precisely what
London shows — infants spared, elderly only moderately hit. So their null is
compatible with our H2 rather than contradicting it.

What they *do* establish is that Denmark's Dec 1891 – Feb 1892 episode was
elderly-concentrated (cluster F, all counties). That anticipates H1 and H3 for
that one wave, and is disclosed in [prereg/deviations.md](prereg/deviations.md)
entry D1 rather than quietly absorbed.

### The Netherlands and Finland: the Dutch answer was already in hand

Scripted access to both national routes is blocked, and in neither case by
something worth defeating:

- **OpenArchieven (NL)** requires an email address on every request
  (`{"error_code":22,"error_description":"Missing required email"}`). That is
  a decision for whoever runs the script — and even
  granted, it means reconstructing aggregate counts from millions of
  individual certificates with per-archive completeness unknown.
- **HisKi (FI)** sits behind a Cloudflare bot challenge. Not bypassed.
- **Delpher** and **Doria** both return 403 to automated fetches. Delpher is
  readable in a browser; a first search for a Dutch monthly-by-age series
  returned nothing.
- **Statistics Denmark** StatBank's historical table `HISB3` begins **1901**,
  so it cannot supply our denominators.

**But the German KGA foreign table already covers Amsterdam weekly**, and 24
other cities besides. Counting distinct city cells across the OCR'd foreign
pages, with the number of pages each appears on:

| | |
|---|---|
| 200+ pages | London, Paris, Copenhagen |
| 170–200 | Trieste, Lemberg, Stockholm, Prague, Brünn, **St Petersburg**, Vienna, Krakow, Christiania, Brussels, Lyon, Odessa, **Amsterdam**, Budapest, Warsaw, Dublin, Rome |
| 50–170 | Liverpool, Edinburgh, Venice, Graz, Glasgow, Manchester, Moscow, New York |

Thirteen countries, weekly, in a source we have already OCR'd. **St Petersburg
is in there**, which Tier C listed as a hard problem.

**The catch stands:** these give total deaths, deaths **under 1 year**, and
causes — not the full age schema. They cannot test H1 or H3. What they can
test is **H2**, which is entirely about infants, and the same table prints
weekly **live births**, which gives a usable infant denominator. See
[prereg/deviations.md](prereg/deviations.md) D2.

**Verdict on the squeeze:** not worth it for the Netherlands or Finland as
national series. Amsterdam arrives free; Finland would be the only genuinely
new population, and it would cost a digitised-volume hunt plus an OCR run for
one more country when we already have four populations on the full schema.

---

## Italy, Finland, Ireland and Norway, checked in the volumes (2026-12-28)

The test: does a printed table cross **age** with **month** of death, for years on both sides of 1889–90?

| Country | What the volumes print | Age by month? | Verdict |
|---|---|---|---|
| **Norway** | *Tabeller vedkommende Folkemængdens Bevægelse*, one volume a year. "Dødsfald, fordelte efter Maaneder og Fødselsaar": deaths by month and **birth year**, for the whole country, towns and countryside | **Yes, 1886–1894** | **Use it** |
| Italy | *Movimento dello stato civile* (1890, 1893 opened): deaths by month and marital status; age by province and year. *Cause di morte* (1888–94 opened): deaths by month and cause for 69 cities | No | Not usable for our question |
| Finland | *Väkiluvunmuutokset* 1890 and 1891: deaths by month, ages by year | No | Not usable |
| Ireland | Registrar General's annual reports 1889 and 1890: deaths by quarter and district, ages by year | No | Not usable. The Dublin weekly returns may have ages, but no scans found |

Not every year was opened for the last three, so a one-off table in another volume is possible.

### Norway in detail

- Volumes: NOS third series nos. [100](https://www.ssb.no/a/histstat/nos/nos_iii_100.pdf) (1886), 110 (1887), 131 (1888), 155 (1889),
  167 (1890), [211](https://www.ssb.no/a/histstat/nos/nos_iii_211.pdf) (1891), 234 (1892), 280 (1893), 302 (1894).
  One page each. The table is no. 14 to 1890 and no. 13 after. 1884, 1885 and 1895 not found yet.
- Groups, by birth year subtracted from death year: 0–4, 5–14, 15–29, 30–59, 60 and over. The labels match in every volume checked.
- Checks: row and column totals on every page, country = towns + countryside, and the five-year volume
  ([no. 276](https://www.ssb.no/a/histstat/nos/nos_iii_276.pdf), table 23) prints 1886–90 sums for every cell.
- **It can test** the over-60s predictions (H1, H3). H4 would need 15–29 or 30–59 in place of 20–40.
- **It can't test** the infant predictions, because babies are inside 0–4.
- Baseline: 1886 to autumn 1889, which meets prereg 01's three-year rule.
- Denominators: Human Mortality Database, country code NOR (not downloaded yet).
- **Seen so far:** the 1891 table, the pooled 1886–90 table and all-age monthly totals for 1886–90. No 1889 or 1890
  deaths by age and month, and no excess or wave dates. The other volumes' numbers were cropped off when checking labels.

## Sweden: no application needed (2026-12-28)

Earlier entries say Stockholm needs a research application. **That is out of date.** SwedPop version 4 (March 2026) gives historical data to
anyone who registers, and includes the Swedish Death Index (deaths, 1830–2024) as well as Stockholm's Rotemannen database. The
[terms](https://swedpop.se/terms-and-conditions/) forbid passing the data on. Completeness around 1890 is not checked.

## Beyond Europe, and Europe again (2026-12-28)

What we need: deaths by **age crossed with month or week**, before 1889 and through 1892 or later.

| Source | Covers | Detail | Effort | Verdict |
|---|---|---|---|---|
| **[Statistical Register of Victoria](https://archive.org/details/statistical-register-of-the-colony-1890)**, Australia (about 1.1 million people) | Age-by-month table found in 1882, 1885, 1888, 1890–95, 1897 and 1898; listed in the contents for 1884, 1886, 1887, 1889 and 1896; 1883 unclear | Every month, by sex, about 25 age groups up to 80+, with totals to check against | One page a year. Free scans; some pages are sideways, and the text layer is poor | **Done**: see RESULTS.md, prereg 05 |
| [Madrid](https://pubmed.ncbi.nlm.nih.gov/29336941/) (Ramiro and colleagues) | July 1888 to December 1892 | 77,169 individual deaths with age and date | Already transcribed; ask the authors | **Strong.** Short baseline, and it stops before 1893 |
| [Bern and Switzerland](https://pmc.ncbi.nlm.nih.gov/articles/PMC5051959/) (Zürcher and colleagues) | 1888–1894 | Influenza and lung deaths by age and *year*; months without ages | Spreadsheet to download | Same kind of evidence as Ireland's certificates |
| [Mexico City](https://vtechworks.lib.vt.edu/server/api/core/bitstreams/b21beb46-da19-42f9-93b5-3cc45ae48be7/content) | Early 1890 | Civil registers give age, cause and address for each death | Handwritten registers, by hand | Possible, but a big job |
| [New York City](https://books.google.com/books?id=470_AQAAMAAJ&pg=PA180) | 1871–1890 in one table | Month by month, but only under 5 and over 5 | Free scan | **Superseded:** a better weekly table exists, see below |
| US Census of 1890 | June 1889 to May 1890 | Months and ages for certain diseases in cities | Free scan | First wave only |
| Massachusetts vital statistics | 1890, 1892 and 1893 checked | Influenza by month; no age-by-month table found by text search | Free scans | Unlikely |
| Buenos Aires | First yearbook, 1891 | Its index lists no age-by-month table. The 1900 yearbook has one ("según edades y meses") | The monthly bulletins aren't checked | Open question |
| New South Wales, South Australia, Queensland | 1890–1893, some years | No age-by-month table found by text search. Queensland prints causes by month | Free scans | Unlikely |
| New Zealand | 1893 yearbook | Yearly tables only | | Main volumes not checked |
| Japan | | A [researcher has estimated](https://www.nippon.com/en/articles/-/12848) extra deaths for 1889–91 from Tokyo and Kanagawa records | Japanese yearbooks, not opened | Ages by month unknown |
| Budapest | A volume on 1886–1890 exists | Unknown | No scan found | Needs a library |
| Uruguay, India, Hong Kong, Barcelona, Lisbon, Prague | | | | Searched only lightly; nothing found |

"Not found by text search" is weak evidence: Victoria's own table is missed that way in several years because the page was scanned sideways.

### New York, Mexico and other US places (2026-12-28)

**New York City: done** ([result](RESULTS.md#new-york-city-prereg-06-run-2026-12-29), 2026-12-29). The notes below were written before the test. The Board of Health's yearly report has a table, "Weekly Mortality from the Principal Causes of Death, with Ages of Decedents": deaths each week
**under one month, one month to a year, total under 5, and 65 and over**, with the total. A monthly version sits beside it.

| Year | Where | Seen? |
|---|---|---|
| 1889 | [Google Books, from p. 47](https://books.google.com/books?id=6n8at1WRtzkC&pg=PA54) | Yes, ages legible |
| 1890 | [Google Books, from p. 147](https://books.google.com/books?id=470_AQAAMAAJ&pg=PA147) | Table found by text search |
| 1891 | [Google Books, second run of pages, from p. 272](https://books.google.com/books?id=lX0aAAAAMAAJ&pg=PA278) | Yes, ages legible |
| 1892 | [HathiTrust](https://hdl.handle.net/2027/uiug.30112054700791) | Yes, ages legible. **Also deaths by month, sex and twelve ages, pp. 314–315** |
| 1893 | Not found yet | |
| 1894 | [Google Books](https://books.google.com/books?id=rYkUR7d-ULwC) | Yes, fold-out legible (file p. 136) |
| 1895 | [Google Books, from p. 103](https://books.google.com/books?id=GvcvwjFZcjIC&pg=PA103) | Fold-out seen, small print |
| 1886–1888 | Not found yet. Under and over 5 by month is in the [1871–1890 table](https://books.google.com/books?id=470_AQAAMAAJ&pg=PA180) | |

**A better table exists for some years.** "Deaths by Age and Sex and Percentage of Each Age" gives every month in twelve ages (under 1, 1–5, 5–10 … 55–65, 65–75, 75 and over).
Read in 1892; the heading is also in 1891 (p. 288), 1894 and 1895. We didn't find it in 1889 or 1890, so the first wave may only have under 1 month, under 1, under 5 and 65 and over.
The bands can't be cut at 60, so a New York test would have to use 65 and over.

**The gaps may be fillable from the city's gazette**, *The City Record* ([city portal](https://a860-gpp.nyc.gov); it refuses scripts, so issues have to be downloaded by hand).

- **Weekly.** The issue of [26 April 1888](https://a860-gpp.nyc.gov/concern/nyc_government_publications/rf55zc815) prints deaths for the week ending 7 April: under 1 month, 1 month to 5 years, 65 and over, and total.
- **Weekly, with full ages.** The issue of [18 January 1887](https://a860-gpp.nyc.gov/concern/nyc_government_publications/zc77sv17q) has the best table yet: one week's deaths under 1, then every five-year
  band to 65–70, and 70 and over. The same heading, "Ages of Decedents", matches at least 65 issues from 1885, 50 from 1886, 32 from 1887 (to September), 22 from 1889 and 30 from 1890 (first-wave weeks included).
- **1888 is weak.** The 20 April issue gives only under 1, 2 and 5, and 70 and over; the 26 April one gives 65 and over but not under 1. We found no issues from November 1888 on the portal.
- **1893 is still missing.** The 150-page supplement of 3 February 1894 is the 1892 report again. "Deaths by age and sex" also matches 15 June and 16 September 1893 and 13 March 1894, probably quarterly
  reports. Not opened.

**Can New York be tested?** Yes, under [prereg 06](prereg/06-new-york.md). HathiTrust has 14 bound volumes of the *City Record* for 1885–1890 ([record 012407959](https://catalog.hathitrust.org/Record/012407959)), and 183 weeks in them have deaths by age:

- **Early layout**, to 10 March 1888: five-year ages, deaths that week. 21 March–12 September 1885, 20 March–11 December 1886, 11 June–10 September 1887, 17 December 1887–10 March 1888.
- **Late layout**, every week from 22 September 1888 to 14 June 1890, so all of the first wave: under 1 month, under 1, 1–2, 2–5, 5–15, 15–25, 25–45, 45–65, 65 and over. It counts deaths *registered* that week, not deaths that happened in it.

Both layouts, and the monthly tables from 1891, can be added up to the same ages: under 1, 1–4, 5–14, 15–24, 25–44, 45–64, 65 and over. 155 of the weeks are before December 1889.
The late layout also reprints under 1 month, under 1, under 5 and 65 and over for the seven weeks before. The first issue therefore adds 4 August–15 September 1888, making 162 weeks, **3.10 years' worth, just over the three our rules ask for**.
They have holes: 1885–1887 have no January to mid-March. The year-earlier column doesn't fill them, because in the 1888–89 issues we checked (4 of 40) it is blank for infants and over-65s.
HathiTrust's text finds the pages (`ocr_harness/city_record_pages.py`) but scrambles the figures, so they have to be read from the scans. The scans are complete and sharp, except 1890 part 2, where we only have the week ending 22 March (the yearly report covers the rest), and the ages in the one issue we read (4 January 1890) add up to its printed total.

**Blindness for a New York test:** we have seen 1892 weekly ages for January to mid-March and monthly for January to May, the 1891 weekly ages for January to mid-March and monthly for May to December,
the 1889 weekly ages for July to September, the 1894 weekly ages for about January to March, single weeks of 1886, 1887 and 1888, the week ending 12 January 1889, the week ending 4 January 1890 with the infants, under-fives and over-65s of the seven weeks before it, and yearly ages for 1890 to 1894.

**Mexico City.** *El Municipio Libre* printed a named list of the dead every day, with ages. At about 285 deaths a week that is roughly 15,000 a year, or over 100,000 entries for 1886–1894.
It is printed, so text recognition could read it, but nothing would check the result, as the lists have no age totals. **It also stopped during the two worst weeks of the first wave**
([Ewing](https://vtechworks.lib.vt.edu/server/api/core/bitstreams/b21beb46-da19-42f9-93b5-3cc45ae48be7/content)). The civil registers fill that hole but are handwritten.

| Other US place | What it has | Verdict |
|---|---|---|
| [Indiana](https://pmc.ncbi.nlm.nih.gov/articles/PMC6468139/) | Yearly influenza and lung death rates by age, 1888–1892; influenza by month without ages | Published already. Same kind of evidence as Ireland |
| New York State | Yearly reports 1889–1894; 1889 gives the share of deaths under 5 by month | Weaker than the city. Later years not confirmed |
| New York and Brooklyn, [federal study](https://archive.org/details/0225232.nlm.nih.gov) | Six years to May 1890, under-5 death rates by month as averages | Useful for a normal year, not for waves |
| Massachusetts | Influenza by month; no age-by-month table found by text search | Unlikely |
| Maine | Deaths by age and month, but registration began in 1892 | Too late |
| Connecticut | Influenza deaths by town and age, 1890–1892 | Labelled causes only |

**Blindness for a Victoria test (written before it was run):** we have seen the full 1890 table (the first wave). Later years were checked only for whether the table exists, with the figures hidden.
**Watch for:** Victoria's seasons are reversed, influenza arrived around March 1890 and returned in spring 1891, and its over-60s population was changing fast
(gold-rush settlers ageing, then people leaving in the 1890s slump), so the 1881, 1891 and 1901 censuses all matter.
