# Valleron supplements: what they actually give us

Files in `Downloaded Sources/Valleron Supplements/`. From Valleron et al., PNAS 2010, 107:8778.

## Dataset S1 — 96 cities, but first wave only

Sheets: `raw_data_96_cities`, `data_96_cities`, `codes`. 96 rows, and per city: name then and now, country then and now, population with its source, mortality source, and the unit used.

**The week columns run from Week 40 of 1889 to Week 13 of 1890 — 26 weeks, the first wave and nothing else.** There is no age breakdown. So this dataset cannot be run through an age-shift pipeline; it is a wave-1 dating and spread resource.

## The real prize: only nine sources produced all 96 cities

The `codes` sheet lists them. Several are single documents covering many places:

1. *Weekly Abstract of Sanitary Reports*, US Marine-Hospital Service, 1889–90
2. S. W. Abbott, in *Twenty-First Annual Report of the State Board of Health of Massachusetts*, Boston 1890
3. **F. Schmid, *Die Influenza in der Schweiz in den Jahren 1889–1894*, Schweizerisches Gesundheitsamt, Bern 1895**
4. Averaged (see Appendix S1 §1.3)
5. *Public Health Reports* 34, 157 (1919)
6. **J. Bertillon, in *Annuaire statistique de la ville de Paris pour l'année 1890*, Paris 1892**
7. **P. L. Friedrich, *Arbeiten aus dem Kaiserlichen Gesundheitsamte* 9, 139 (1894)**
8. H. F. Parsons, *Report on the Influenza Epidemic of 1889–90*, Local Government Board, London 1891
9. **J. Teissier, *L'influenza de 1889–1890 en Russie*, Paris 1891**

## Appendix S1 has a section "References selected for age specific data"

The authors collected age-specific sources even though the paper never analysed age. The citations under that heading:

| Source | Covers | Why it matters |
|---|---|---|
| **Schmid (1895), *Die Influenza in der Schweiz in den Jahren 1889–1894*** | Switzerland, **all waves 1889–94** | A contemporary official monograph spanning every wave with age data. Almost certainly the basis of Suter et al. 2024. |
| **Friedrich (1894), *Die Influenza-Epidemie 1889–1890 im Deutschen Reiche*** | The whole German Empire | Published in *Arbeiten aus dem Kaiserlichen Gesundheitsamte* vol. 9. A single Reich-wide monograph with age data — **potentially a shortcut around OCRing 20 volumes of the KGA weeklies.** Check this before committing to that OCR job. |
| **Bertillon (1892), *La grippe à Paris et dans quelques autres villes de France et de l'étranger en 1889–1890*** | Paris plus other French and foreign cities | Bertillon's own analysis with age data. **This may solve Paris without Gallica or the BMO entirely.** |
| Teissier (1891), *L'influenza de 1889–1890 en Russie* | Russian Empire | A French mission report; the most accessible route into Russian data. |
| Brunon (1890), *Rapport sur la marche de l'épidémie de grippe dans la Seine-Inférieure…* | Rouen region, Nov 1889 – Feb 1890 | Local French detail. |
| Sisley (1891), *Epidemic influenza: notes on its origin and method of spread* | General | |
| Abbott (1890), *The influenza epidemic of 1889–90* | Massachusetts | |
| Parsons (1891), *Report on the Influenza Epidemic of 1889–90* | England, many towns | Already on the problem page. |

Note the pattern: most are **first-wave-only** (1889–90). **Schmid is the exception that covers 1889–1894**, which is exactly the comparison the problem asks for.

## Caveat on extraction

Appendix S1 is a binary `.doc`; I pulled the text with a crude byte-level extraction, so the citations above are reconstructed from embedded EndNote records rather than read off a rendered page. Titles and years should hold up, but confirm against the rendered document before citing. I have not read §1.3 (the averaging method) or the per-city source assignments in detail.
