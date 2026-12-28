# First real OCR results — PaddleOCR-VL on the KGA tables

Scored 2026-12-17 on the first 7 pages to come off the Colab T4, while the rest ran.

## The headline

**485 of 490 arithmetic checks pass — 99.0%.**

These are the tables' own printed redundancies (sex splits, age columns summing to total
deaths, twelve months summing to the annual row, rate against population), so this is a
real measure on our own pages, not a benchmark score.

## PaddleOCR-VL returns HTML, not pipe-markdown

The output is a JSON object whose `markdown_texts` holds proper `<table>` markup with
**rowspan and colspan preserved**. The hierarchical header survives intact, and each city's
name arrives as a single cell spanning its twelve month rows:

```html
<td colspan="9">Alter der Gestorbenen</td>
<td rowspan="2">21 bis 30 Jahre</td>
<td rowspan="12">Wien. +</td>
```

That is far better than I expected, and it is why the parser can be **header-driven**:
it maps columns by reading the header text, so the coarse 1885–88 bracket schemes and the
stable ten-bracket scheme from 1889 both parse without being told which is which.

## The central hypothesis held

From `OCR_OPTIONS.md`: *"our tables are overwhelmingly numerals, and numerals are not
Fraktur... the Fraktur problem lives in the headers and row labels."*

Exactly what happened. The **numbers** pass 99% of arithmetic checks, while the **labels**
carry visible Fraktur errors:

- "Hamburg und Vorore" (should be *Vororte* — dropped a t)
- "Gresden" (should be *Dresden* — D read as G)
- "Pro mille der Bewölkerung" (should be *Bevölkerung* — v read as w)

So the plan stands: trust the digits, verify the labels once per table type by hand.

## Cities found so far

Wien, Breslau, München, Nürnberg, Leipzig, Berlin, Hamburg und Vororte, Brüssel, Dresden.

**Vienna and Brussels are in the series** — the German weeklies carry foreign cities too,
which widens the geographic coverage beyond what the index implied. (Vienna needs the
1890–92 boundary-change caveat from the triage.)

## Still open

- **5 failed checks** out of 490, not yet examined. Some will be OCR, some may be printers'
  errors like the Berlin September cell in `ERRATA.md`; triangulation should separate them.
- **Several pages return no annual row**, so the strongest check (twelve months against the
  printed total) does not run on them. Those pages may label the total differently or use
  quarters — the 1885 header says "Beobachtungs-Monate bezw. Quartale".
- **Population is missing on some blocks**, so the rate check is skipped there.
- The remaining pages of the 35 were still running.

---

# How much of a problem are the labels? (measured over 11 pages)

Short answer: **small, and self-correcting.** Sixteen distinct city strings appeared, but they
collapse to about twelve real cities, and most of the "variation" is not OCR error at all:

| What came out | What it is |
|---|---|
| `Wien` / `Wien.$^{1)}$` | same city, footnote marker |
| `Brüssel.1)` / `Brüssel.$^{2)}$` | same city, footnote marker |
| `Hamburg` / `Hamburg und Vorore` | same city, dropped a *t* |
| `Dresden` / **`Gresden`** | **the only genuine misread so far** |

Cities seen: Berlin (3×), Breslau (3×), München (3×), Leipzig (2×), Wien, Nürnberg, Hamburg,
Brüssel, Dresden, Aachen, Elberfeld, Stockholm.

So yes — your instinct is right. Build the canonical city list once from a couple of pages,
then fuzzy-match everything else against it. The set is small and the cities repeat heavily.

**Better still, you don't have to trust the label at all.** The printed population is a
near-unique fingerprint: Berlin 1,337,308, Breslau 301,120, Hamburg 476,662, Dresden 254,679.
A garbled city name can be resolved against its population without looking at the page.

**Header layouts:** seven distinct bracket sets over 11 pages, but they are variants of two
families — one with the 0–1 and 1–5 brackets split legitimate/illegitimate, one without —
plus two genuine oddballs in 1885–86. Checking one page per family is a handful of pages for
the whole series, not 35. And the parser maps by header *text*, so it adapts on its own; the
eyeballing is only to confirm it guessed right.

Scoring held steady as more pages landed: **709/717 = 98.9%** at 11 pages.

---

# OCRia-nano: fast, and genuinely impressive for its size — but not accurate enough

Ran LiteParse 2.26.0 with `ocria-nano` on the Berlin 1890 page, on an ordinary laptop CPU.

**Speed: 10.6 seconds.** Against 130 s/page for PaddleOCR-VL on a T4. That is **12× faster,
on a CPU, from a model roughly 1/28th the size.** It even ships a table model
(`tablenet.onnx`, 25 MB).

**Accuracy against our hand-keyed Berlin block: 179/240 cells = 74.6%**, read positionally.
Eight of the twelve months came back *perfect* (20/20); two rows were partly wrong and two
could not be located at all.

**The failure mode is structure, not character recognition.** The digits it reports are
right; it merges neighbouring cells. January came out as:

```
<td colspan="2">2268 2128</td><td colspan="4">4396 144 1641 1537</td><td>3178 24,43</td>
```

Every one of those numbers is correct — they are just not in separate cells. Sometimes the
token count matches the colspan (recoverable by splitting), sometimes it doesn't.

**Verdict: a fun result, not the backbone.** 74.6% against PaddleOCR-VL's ~99% is not close,
and the errors are exactly the kind that put a number in the wrong column. Worth revisiting
if a later version improves cell segmentation, because the speed is remarkable — 10 s/page on
CPU would put a thousand weekly pages at under three hours on a CPU, no GPU at all.

One idea it does open: a **cheap-first cascade** — run OCRia-nano over everything, score with
the arithmetic checks, and send only failing pages to PaddleOCR-VL. At a 2-in-3 page failure
rate the saving is thin today, but if its structure improves the economics flip.

---

# Modal run: the OCR is excellent, the parser is the weak link

Scored against the hand-keyed Berlin 1890 block, **bypassing the parser entirely** and
matching numbers positionally:

| month | cells correct |
|---|---|
| February – December (11 months) | **20/20 each — exact** |
| January | row not located |

**220/240 = 91.7%**, and the single miss is an artifact of my matcher, not the OCR: January's
row carries the population text `(1 53 302 Einw.)` in the same cell, so the leading numeric
tokens are the population and the row no longer starts with the value being matched on.

**So PaddleOCR-VL is reading these tables essentially perfectly.** Every digit in eleven
consecutive months agrees with a human reading of the page.

## The parser, by contrast, breaks on 1890 onward

Whole-pipeline scoring sits at ~81%, but that number measures *parsing*, not OCR:

- 1885–1889 pages: near-perfect (24/24, 167/168, 151/154, 97/100 …)
- 1890+ pages: poor (0/24, 49/80, 0/17 …)

Three distinct bugs, found by reading the failing page's structure:

1. **`dar. eheliche` subset rows repeat the year label.** They match `Jahr 1890` and overwrite
   the real annual row with legitimate births only, so every twelve-months-against-the-total
   check then fails. Fixed.
2. **English month spellings** appear in the OCR — `October` for Oktober — so those rows were
   dropped and the annual check failed on an 11-month sum. Fixed.
3. **The city name shares its spanning cell with the population**, so on most rows only
   `(217 738 Einw.)` is visible and the city is not. Partly fixed; still the main defect.

An attempt to rewrite the row loop as a two-pass segmentation scored *worse* (75.5% against
83.9%) and was reverted. Noted so it is not tried again.

## Why this does not block the overnight run

**The raw OCR markdown is the durable artifact.** Parsing it is a free, offline, repeatable
text transformation — the parser can be rewritten tomorrow and re-run over saved files at no
cost. The GPU step is the expensive, time-boxed one, and it is demonstrably producing good
output. So the right order is: get the weekly pages OCR'd overnight, fix the parser against
them in the morning.

---

# Parser rewrite: three bugs fixed, and the real defect finally located

## What changed

**1. Segmentation no longer depends on the city name.** The old parser keyed blocks
by city, but PaddleOCR gives the name to only *some* rows of a block — the name shares one
spanning cell with the population, so Berlin's January–July arrived labelled
`(1 53 302 Einw.)` and August–December labelled `Berlin.`. One city became two partial
blocks, neither holding twelve months, so every months-against-annual check on the page
failed. Blocks are now cut where the **month sequence restarts**, which reads only the month
column and needs neither the name nor the annual label.

**2. The subset test was wrong.** It required `dar` at the *start* of the label, but the row
actually reads `Jahr 1890...... | dar. eheliche`. So the legitimate-births-only subset was
classified as the annual row and overwrote the real figures.

**3. The annual row sits one column to the left.** Month rows carry two label cells
(`(... Einw.) | Januar......`), the annual row carries one (`Jahr 1890......`), so its data
starts a column earlier. The parser now measures the shift per block against the months'
column sums rather than assuming it.

## Measured, over 29 pages

| | checks | passed | rate | blocks | with 12 months | with annual |
|---|---|---|---|---|---|---|
| old | 1388 | 1092 | 78.7% | 65 | 52 | 41 |
| new | 1195 | 1038 | **86.9%** | 65 | **56** | 32 |

Segmentation plainly improved — four more complete blocks. **But read that rate with
suspicion:** the check count fell by 193, and a parser that drops the annual row scores well
on what remains while losing the strongest check available. Some of the 41→32 drop is the
subset row correctly no longer masquerading as annual; I cannot show from these aggregates
alone that none of it is genuine annual rows lost.

## The actual defect, located at last

Against the hand-keyed Berlin 1890 block the totals are **exactly right**:

```
died_total      33393   = sum of the twelve months, exactly
rate printed    21.51
rate implied    21.51   (33393 / 1,552,302 x 1000)
```

Two independent confirmations. But:

```
age columns found: 2 of 12
```

**`map_columns` is resolving only two of the twelve age brackets.** The parser recovers births,
deaths, and rates correctly and loses most of the age detail — which is the entire payload.
The pass rate looks respectable because the checks that survive are the ones on columns that
*are* mapped.

So the next job is `map_columns` and `bracket_label` against the hierarchical header, where
0–1 and 1–5 are each split *ehelich / unehelich* across a two-row header. That is a header
problem, not a segmentation problem, and it is now the only thing between the OCR and usable
age series.

## A correction to something I claimed earlier

I wrote that "the pages carry their own denominators" because each city's population is
printed in the margin. **The OCR of those populations is not reliable**: Berlin's printed
1,552,302 comes through as `(1 53 302 Einw.)`. The populations must either be verified against
the images or — better — recovered by inverting the printed rate column, which is numeric and
does come through cleanly. The rate check above shows that inversion works.

## The age columns: fixed, by not reading the header at all

I fetched the page image and read the header myself. The layout is exactly the twelve-column
schema already in `schema.py`:

| group | columns |
|---|---|
| Geburten | männlich, weiblich, Summe, Todtgeborene |
| Todesfälle | männlich, weiblich, Summe, auf 1000 Einw. |
| Alter der Gestorbenen | 0–1 *ehelich/unehelich*, 1–5 *ehelich/unehelich*, 5–10, 10–15, 15–20, 20–30, 30–40, 40–60, 60–80, 80+ |

**Why the OCR failed on it.** The captions for the single-width bracket columns are printed
**rotated 90°**. PaddleOCR mangles them: "5 bis 10 Jahre" came back as "1 bis 10 Jahre",
"20 bis 30" as "40 bis 45", and the last brackets vanished entirely. Only the two-column
captions, "0 bis 1 Jahr" and "1 bis 5 Jahre", are set horizontally — and those are precisely
the two that survived. That is the whole of the "2 of 12 age columns" problem.

**The fix is to stop reading the header.** The layout is fixed across the series from data
year 1889, and the printed totals *select* it: the correct mapping is the one where
male + female = Summe for births and for deaths, and the twelve age cells sum to the death
total. `map_columns_positional()` tries every plausible start column and keeps the offset the
arithmetic endorses, falling back to the header-driven mapper for the older bracket schemes.

Checked against the page image, Berlin's January now parses exactly:

```
ages  parsed 704 188 422 29 89 35 64 212 294 531 516 94
      image  704 188 422 29 89 35 64 212 294 531 516 94
births 2268 2128 4396      deaths 1641 1537 3178        all exact
```

## Where the parser now stands, over 29 pages

| | checks | passed | rate | 12-month blocks | age cells |
|---|---|---|---|---|---|
| before | 1388 | 1092 | 78.7% | 52 | 481 |
| after | **1768** | **1597** | **90.3%** | **56** | **539** |

Both the number of checks and the pass rate went up, which is the combination that matters —
the earlier intermediate version scored better only by checking less. The one figure that
fell, blocks carrying an annual row (41 → 32), is the `dar. eheliche` subset row correctly no
longer being mistaken for the annual total.

**General lesson worth keeping:** where a table prints its own totals, use them to *choose*
the column mapping, not merely to grade it afterwards. It turns an OCR problem into an
arithmetic one, and arithmetic is the part these scans get right.

---

## 2026-12-18 — The rate column gives us the denominators, and a per-month error check

The printed marginal population is unusable: Berlin's `1 552 302` OCRs as
`1 53 302`. But the death-rate column is clean, so inverting it recovers the
denominator the compiler actually used.

One wrinkle had to be solved first. **Cities in this series do not share an
annualisation convention.** Some weight each month by its real length
(`rate = deaths / pop * 1000 * 365 / days`), others treat every month as a
twelfth of the year (`* 12000`). The two differ by up to 3 per cent — large
next to the 0.1 per cent scatter of the correct one, so the convention can be
chosen from the data by taking whichever yields a smoother population series.

On the 1890 Berlin page, by block:

| block | days model | uniform model |
|---|---|---|
| Berlin | 1,551,800, cv 0.95% | 1,564,007, cv 3.17% |
| München | 324,034, cv 2.95% | **329,771, cv 0.09%** |
| Dresden | **271,705, cv 0.02%** | 276,845, cv 2.84% |
| Hamburg | 548,806, cv 4.10% | **559,331, cv 0.09%** |

Validated against the few marginal populations that OCR'd cleanly:

| printed in margin | recovered | error |
|---|---|---|
| `(280 200 Einw.)` | 280,185 | 0.005% |
| `(128 800 Einw.)` | 128,746 | 0.04% |
| 1 552 302 (from the page image) | 1,552,441 | 0.009% |

So we have month-by-month denominators, which is finer than the annual
interpolation Suter et al. had to use — and from the same page as the numerator.

### Scoring effect

Because the rate check previously compared against the garbled printed
population, it failed on every single row. Fixed, it both passes and covers a
column that was unverified before:

| kind | checks | failed | pass |
|---|---|---|---|
| sex | 1167 | 11 | 99.1% |
| rate | 424 | 7 | 98.3% |
| annual | 449 | 80 | 82.2% |
| age | 108 | 36 | 66.7% |
| **total** | **2148** | **134** | **93.8%** |

Up from 1768 checks at 90.3%. More checks *and* a higher pass rate.

### Where the remaining failures live

They are not spread evenly, which matters for how much hand-checking is left:

- **16 of 29 pages have zero failures.**
- Three pages hold 95 of the 134 failures.
- 21 of 65 city blocks are implicated at all; the rest are clean.

The block-level clusters have identifiable causes rather than being random
digit errors: a missing annual row invalidates all eight of its column checks
at once (München and Hamburg on `1888_bsb11465141_298`, 17 each), and Nürnberg
on `1891_bsb11465148_186` is a block where neither annualisation convention
fits well (cv 2.2% and 3.3%), so the recovered denominator is itself suspect.

## Weekly OCR complete for the pandemic window (2026-12-18)

The Kaggle retarget run finished: `DONE 78/78 pages`. Worth noting that
`kaggle kernels status` kept reporting RUNNING for some time afterwards —
it covers notebook rendering and output commit too, so **status is not a
reliable completion signal; the log is**.

Two T4s, ~146 s/page per worker, ~73 s/page effective. Free.

76 of the 78 retargeted pages carry a real table (**97.4 %**), against the
100 % precision the stub-header verifier predicted — so the verifier is very
slightly optimistic, not wrong. The run was heavily weighted to 1893–94
(51 of 78), exactly the years the old caption-based targeting had missed.

**555 unique weekly pages now OCR'd**: 237 German-cities tables, 311
foreign-cities tables.

### Season coverage, Nov–Apr, 26 weeks

| year | German | foreign |
|---|---|---|
| 1889 | 24 | 24 |
| 1890 | **25** | **25** |
| 1891 | 23 | 22 |
| 1892 | 25 | **26** |
| 1893 | 22 | 24 |
| 1894 | 22 | **25** |
| 1895 | 2 | 8 |

1889–1894 is essentially complete for both series. 1895 is thin because the
Modal run stopped at 172 of 296 German pages when the spending cap hit; those
124 pages are the backlog.

### Three measurement bugs found while checking this, all mine

Each made coverage look worse than it is, and each is worth remembering
because they are the generic failure modes of parsing a printed series:

1. **The two series date themselves differently.** The German table prints
   `"7. Woche vom 16. bis 22. Februar 1890."`; the foreign one **drops the
   ordinal** — `"Woche vom 16. bis 22. Februar 1890."` A regex requiring the
   week number scored every foreign page as undated. Fixed by deriving the
   week from the *end date*, which both print.
2. **"März" did not parse**, because the OCR renders the umlaut as a
   replacement character and a naive three-letter prefix map misses it. This
   silently deleted **weeks 9–13 of every year in both series** — a gap so
   regular it was obviously systematic rather than real. Fixed by stripping
   to ASCII before matching.
3. **Scanning only the first 9,000 characters** of a page lost all of 1894
   foreign, where the caption sits past 15,000. Fixed by scanning the page.

The lesson that generalises: **a gap that repeats on the same weeks every year
is a parser bug, not an archive gap.** Reproduce with `weekly_coverage.py`.

## The weekly parser (2026-12-18)

`ocr_harness/weekly_parse.py`. The weekly tables are shaped differently from
the monthly ones — one row per city rather than one block per city, and no age
breakdown beyond "0 bis 1 Jahr alt":

```
Namen der Staedte | Einwohner | Lebendgeborene | Totgeborene |
Gestorbene: im Ganzen, davon 0 bis 1 Jahr | auf 1000 Einw.: Woche, Vorjahre |
12 Todes-Ursachen
```

**11,970 city-week rows across 85 cities.**

| check | n | pass |
|---|---|---|
| rate: deaths / pop × 52 000 = printed rate | 11,595 | **96.7 %** |
| under-1 ≤ total deaths | 11,382 | **99.7 %** |
| twelve cause columns sum to total deaths | 4,117 | 66.0 % |

The causes check is the one that does not work yet. The cause block's column
count differs between the German and foreign series and ends in a further
"im Ganzen / Kinder bis 1 Jahr" sub-block that my slice does not model. Causes
are a secondary control for diagnostic drift, not an input to the age
question, so this is logged rather than fixed now. **Everything the analysis
needs — population, births, deaths, under-1 deaths — is covered by the two
checks that do pass.**

### Four bugs, each the kind that corrupts a series quietly

**1. Two different cities were being merged.** The series carries both
*Frankfurt a. M.* and *Frankfurt a. O.*, and the OCR renders the second as
"a. D." about 40 % of the time. A prefix-matching rule folded them into one
city with 299 rows where its neighbours had 206. Now they are kept apart by an
explicit rule that runs before any other matching, and an unrecognised label is
**dropped rather than guessed**.

**2. My hand-written city list was missing a third of the German cities** —
Dortmund, Lübeck, Mannheim, Bochum, Duisburg, Charlottenburg, Karlsruhe and
more, each appearing ~150 times. Replaced by `cities.json`, **derived from the
corpus**: every row label seen 30+ times, with OCR variants merged by hand.
Rows parsed went from 7,308 to 11,970 and cities from 58 to 85.

**3. About 20 % of rows carry a cut-off note** — "Brünn bis 15. Februar" —
marking a row that does **not** cover the full nominal week. This fragmented
those cities into one label per date, and would have biased their counts
downward if read as full weeks. Now stripped into a `partial_note` field so
such rows can be excluded or adjusted deliberately.

> **Correction, 2026-12-28:** point 4 below is wrong. The extra digit is a footnote mark, not the under-1 count. See deviation D11.

**4. The deaths total and the under-1 count are sometimes merged into one
cell.** Dresden printing 127 deaths of which 5 under 1 comes back as `1275`.
This hit whole cities systematically — Bremen 77 % of rows, Dresden 76 %,
Freiburg 76 % — which is what gave it away: random OCR noise does not pick
favourites.

It is repairable without guessing, by the same principle as the monthly
column mapping: **the printed rate pins the true total, so try every split
point and keep the one that reproduces the rate.** 679 rows repaired, all 679
now pass, and the under-1 count falls out for free. Rate check 90.9 % → 96.7 %.

The recurring lesson, now three times over: *a failure concentrated on
particular cities or particular weeks is a parser bug; the printed
redundancies are strong enough to repair it, not merely to detect it.*

## 2026-12-22: backlog and off-season collected

Backlog 363/363 and off-season 159/159, all readable, now in
`ocr_harness/runs/weekly_backlog` and `weekly_offseason`.
Corpus: 28,880 city-week rows, 85 cities (before de-duplication).

| check | n | pass |
|---|---|---|
| rate | 28,120 | 97.6% |
| under-1 <= total | 27,457 | 99.8% |
| causes sum to total | 26,938 | 92.9% |

**Double-counted cause columns, fixed.** The diarrhoea total is followed by
"of which" columns that were being added on top of it. Nearly invisible in winter,
fatal in summer. One column choice is now made per table, by exact agreement
with the printed totals. Chosen on half of each table's rows and scored on the
other half, the off-season pass rate went from 44.3% to 91.9%.

**Coverage.** Both series now span the full year for 1889-1893. Thin spots:
1894 foreign (14 off-season weeks), 1895 both series (German 2 weeks, foreign
8), and 1886-88 German (partial).

**Known losses.** Fourteen of the 522 new pages yield no rows. Of the eight
off-season ones, five tables were cut short by the OCR model (re-run needed),
two lost their caption, and one foreign page is unexplained. The six backlog
pages have not been looked at.
