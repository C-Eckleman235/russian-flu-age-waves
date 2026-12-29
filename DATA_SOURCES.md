# Data sources and attribution

Every source below is cited as its provider asks. **No downloaded data file is
redistributed in this repository**; it holds only our transcriptions and figures we worked out
from the sources. Everything we download lives in `Downloaded Sources/`, which is gitignored; the scripts fetch or read it from
the paths and URLs recorded here, so the analysis reproduces without us
re-hosting anyone else's work.

## Terms at a glance

"Source's terms" is what the holder of the scans or data states, checked on 28 December 2026. "In this repo" is what we share, and on
what terms. The printed originals are from the 1880s and 1890s, apart from London's 1900 report and Victoria's 1901 census.

| Source | Source's terms | In this repo |
|---|---|---|
| Imperial Health Office journal, scans from the Bayerische Staatsbibliothek (BSB) | [No copyright, non-commercial use only](https://rightsstatements.org/vocab/NoC-NC/1.0/) | Raw page text in `ocr_harness/runs/`: [CC BY-NC 4.0](ocr_harness/runs/LICENSE.md). Tables of figures (`data/german_weekly*.csv`, `data/foreign_weekly.csv`, `data/city_age_monthly.csv`, `data/city_population.csv`): CC BY 4.0 for our work, but see the note below. Image `writeup/hamburg_1890.jpg`: the library's terms, not ours |
| 1890 German census, BSB scan | The same mark | `data/city_age_1890.csv`: CC BY 4.0, same note |
| Neefe's city yearbook, Internet Archive | [Public domain mark](https://creativecommons.org/publicdomain/mark/1.0/) | `data/city_age_1890_added.csv`: CC BY 4.0 |
| Victoria's Statistical Register, Internet Archive | The uploads are marked [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/): non-commercial, no altered versions | Figures only, no images or page text. `data/victoria_*`: CC BY 4.0, same note |
| Statistics Norway | [CC BY 4.0](https://www.ssb.no/en/diverse/lisens) for its website | `data/norway_*`: CC BY 4.0 |
| Ireland, scans from NISRA | [Open Government Licence](https://www.nisra.gov.uk/crown-copyright), Crown copyright | `data/ireland_influenza_by_age.csv`: CC BY 4.0, crediting NISRA |
| New York's Board of Health reports and census | Printed before 1931, so public domain in the US. Google asks that its scans and their OCR not be redistributed | Figures only (`data/newyork_*.csv`): CC BY 4.0. No scans or page text |
| Hanlon, London | CC BY 4.0 | Weekly totals and model output, crediting Hanlon |
| Human Mortality Database | CC BY 4.0, asks people to link rather than copy | No data files |
| Suter and colleagues, Switzerland | No licence stated | No data files |
| PandemiX Center, Denmark | No licence stated | No data files |
| London County Council report, Wellcome Library | Not checked | A few population figures, cited |

**Note on figures from restricted scans.** Death counts are facts, and the books they come from are out of copyright, so we think sharing our own tables of them
is fine. That is our reading, not legal advice or something the libraries have confirmed. If you plan commercial use, check with the library first.

---

## Human Mortality Database — age denominators

**Licence: CC BY 4.0. Attribution required; redistribution of the data files
is not what they want, so we link and cite rather than commit them.**

> HMD. Human Mortality Database. Max Planck Institute for Demographic Research
> (Germany), University of California, Berkeley (USA), and French Institute for
> Demographic Studies (France). Available at
> [www.mortality.org](https://www.mortality.org).

Downloaded 2026-12-18. Series used: `Exposures_1x1.txt` (period exposure to
risk, person-years, by single year of age), for

| code | country | HMD coverage |
|---|---|---|
| `DNK` | Denmark | 1835–2025 |
| `CHE` | Switzerland | 1876–2025 |
| `GBRTENW` | England & Wales, total population | 1841–2022 |
| `NLD` | Netherlands | 1850–2024 |
| `NOR` | Norway, fetched 2026-12-28 | from 1846 |

Collapsed to the six pre-registered bands for 1884–1896 and kept locally as
`Downloaded Sources/hmd/exposures_bands_1884_1896.csv`. Requires a free
account; the files are at
`https://www.mortality.org/File/GetDocument/hmd.v6/<CODE>/STATS/Exposures_1x1.txt`.

For Norway, save the file unchanged as `Downloaded Sources/hmd/NOR_Exposures_1x1.txt`, where `norway.py` looks for it.

For the yearly test, download `Deaths_1x1` and `Exposures_1x1` for FIN, NLD, BEL, FRATNP, ITA, CHE, GBRTENW and GBR_SCO. Add up the Total column for ages 20–59 and
60+ in each year from 1850 to 1913, and save `Downloaded Sources/hmd/annual_bands.csv` with the columns `country,y,d20,d60,e20,e60`.

## Statistics Norway — deaths by month and birth year

> Det statistiske Centralbureau. *Tabeller vedkommende Folkemængdens Bevægelse*, 1886–1894. Norges officielle
> Statistik, third series, nos. 100, 110, 131, 155, 167, 211, 234, 280 and 302; five-year volume, no. 276.

Table 14 (1886–1890) or 13 (1891–1894) of each volume, read by eye into `data/norway_printed.txt` and rebuilt as
`data/norway_monthly.csv` by `code/norway_build.py`. All 1,547 checks against printed totals pass.

## Victoria, Australia — deaths by month, sex and age

> Government Statist. *Statistical Register of the Colony of Victoria*, 1884–1895. Scans: Internet Archive, items `statistical-register-of-the-colony-YYYY`.

"Ages at Death: Summary by Months", page images n102 (1884), n108, n109, n458, n464, n578 (1889), n460 (1890), n516, n437, n410, n424, n391 (1895). Read by eye into
`data/victoria_printed.txt` and rebuilt as `data/victoria_monthly.csv` by `code/victoria_build.py`. All 1,032 checks against printed totals pass. The full-size 1891 image is damaged
on the server, but the half-size one (`_w1600`) is fine. Population and births are from the 1884 and 1895 registers, age shares from the *Census of Victoria 1901*, table XXIX.

## New York City — weekly deaths by age

> *The City Record*, 1885–1890, bound volumes on [HathiTrust](https://catalog.hathitrust.org/Record/012407959). Board of Health, yearly reports for 1889–1892, 1894 and 1895
> (links in [SOURCE_TRIAGE.md](SOURCE_TRIAGE.md#new-york-mexico-and-other-us-places-2026-12-28)).

Read by PaddleOCR-VL, then by eye where a printed sum failed, into `data/newyork_transcribed.csv`. `ocr_harness/newyork_series.py` checks it and builds `data/newyork_weekly.csv`.
To 10 March 1888 the tables count deaths that happened in the week; from 4 August 1888, deaths registered in it. The page text isn't shared, because Google asks that it not be.

## Registrar-General for Ireland — influenza deaths by age

Detailed annual reports for 1890–1895, table XI (1890) or XII (1891–1895), scanned by [NISRA](https://www.nisra.gov.uk).
Read by eye into `data/ireland_influenza_by_age.csv`; every year adds up to its printed total.

## Hanlon — weekly London mortality

> Hanlon WW (2023). *Weekly Mortality by Cause of Death in London, 1870–1939*.
> UK Data Service. [10.5255/UKDA-SN-855064](https://reshare.ukdataservice.ac.uk/855064/)

CC BY 4.0, no registration required. `writeup/london_weekly.json` and `excess_london_*.json` are derived
from it: weekly totals, and expected and excess deaths from our model.

## Suter, Devos, Matthes and Staub — Switzerland

> Suter J, Devos I, Matthes KL, Staub K. The health and demographic impacts of
> the "Russian flu" pandemic in Switzerland in 1889/1890 and in the years
> thereafter. *Epidemiology and Infection.* 2024;152:e174.
> [doi:10.1017/S0950268824001651](https://doi.org/10.1017/S0950268824001651)

Data and R code: [github.com/kasparstaub/RussianfluSwitzerland](https://github.com/kasparstaub/RussianfluSwitzerland).
The repository was private at publication and was made public on request in
December 2026.

## PandemiX Center — Denmark

> PandemiX Center, Roskilde University.
> [github.com/PandemiXCenter/SignatureFeatures19thCentury](https://github.com/PandemiXCenter/SignatureFeatures19thCentury)

Accompanies:

> Pedersen RK, Ingholt MM, Van Wijhe M, Andreasen V, Simonsen L. Identifying
> signature features of epidemic diseases from 19th century all-cause mortality
> data. *Am J Epidemiol.* 2025;194(2):460–468.
> [doi:10.1093/aje/kwae187](https://doi.org/10.1093/aje/kwae187)

The repository states no licence, so we don't copy its files. To rerun Denmark, save its daily deaths file as
`Downloaded Sources/pandemix/entire.csv` and run `python ocr_harness/denmark_series.py`.

See [prereg/deviations.md](prereg/deviations.md) D1 for what their published
results mean for the blindness of our Danish tests.

## Bayerische Staatsbibliothek — the German weekly and monthly tables

> *Veröffentlichungen des Kaiserlichen Gesundheitsamtes*, digitised by the
> Bayerische Staatsbibliothek, [digitale-sammlungen.de](https://www.digitale-sammlungen.de/).

The library marks the scans "no copyright, non-commercial use only"
([NoC-NC 1.0](https://rightsstatements.org/vocab/NoC-NC/1.0/)). Page images are fetched on demand by
the OCR harness and are not committed, apart from one cropped table in `writeup/`. Our raw OCR text of them is in
`ocr_harness/runs/`, under [CC BY-NC 4.0](ocr_harness/runs/LICENSE.md) to match the library's condition.

## London County Council Medical Officer of Health — London denominators

> *Annual Report of the Medical Officer of Health, London County Council*,
> 1900. [wellcomelibrary.org/moh/report/b18252497](https://wellcomelibrary.org/moh/report/b18252497)

Freely available and fully transcribed by the Wellcome Library.

## 1890 census — ages by city

> *Statistik des Deutschen Reichs*, Neue Folge, vol. 68, p. 134 (census of
> 1 December 1890). Bayerische Staatsbibliothek, bsb11459457, scan 254.

Keyed by eye into `data/city_age_1890.csv`; every row sums exactly.

Ages for Dresden and Elberfeld come from a second book:

> Neefe M (ed.). *Statistisches Jahrbuch Deutscher Städte* 3. Breslau: Korn, 1893, pp. 276–279.
> [archive.org/details/bub_gb_VWszAQAAMAAJ](https://archive.org/details/bub_gb_VWszAQAAMAAJ)

Keyed by eye into `data/city_age_1890_added.csv`.
