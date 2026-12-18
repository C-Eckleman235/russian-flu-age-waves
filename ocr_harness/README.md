# OCR test harness

Model-agnostic. A backend turns a page image into a `Page`; the validator scores it against
the table's **own printed redundancy**. No hand-keyed answer key is needed to score a model,
which is what makes this cheap to run across many candidates.

## Why this works

The KGA tables carry four independent internal checks. All four were confirmed exact on
Berlin 1890 (volume 15,a, canvas 296, printed p. 276):

| # | Check | What it covers |
|---|---|---|
| 1 | `died_m + died_f == died_total` (same for births) | the sex-split columns |
| 2 | the twelve age columns sum to `died_total` | every age cell |
| 3 | the twelve monthly rows sum to the printed `Jahr NNNN` row | every cell, by column |
| 4 | `died_total / population * 1000 == printed rate` (annual row) | the rate and the population |

Checks 2 and 3 cross each other, so when a row and a column fail by the same amount, the
bad cell sits at their intersection. `triangulate()` reports it by name. On the first page
we ran, this localised a **typesetting error in the 1891 original** — see `../ERRATA.md`.

The score reports cells covered separately from checks passed, because "every check passed"
is not the same as "every number is right": a cell no check touches is unverified.

## Layout

| File | Purpose |
|---|---|
| `fetch_pages.py` | downloads the test-set page images from BSB's IIIF endpoint |
| `schema.py` | the table's column and block structure |
| `backends.py` | swappable models; add one by writing `.extract()` and registering it |
| `validate.py` | the four checks, scoring, and triangulation |
| `run_harness.py` | driver: run a backend over the pages and print scores |
| `make_ground_truth.py` | hand-keyed Berlin block, for cell-level comparison |
| `ground_truth/` | the keyed reference |

Images live in `../Downloaded Sources/page_images/`, kept apart from the code.

## Use

```
python fetch_pages.py "../Downloaded Sources/page_images"
python run_harness.py --backend json --json-dir ground_truth
python run_harness.py --backend paddleocr-vl --save runs/paddle
```

## Test set

Eight pages, one per data year 1889–1894 plus 1885 and 1886. The two early years use the
older, coarser bracket layout, so they show whether a model's failures are about the script
or about the layout.

## Adding a backend

```python
class MyBackend(Backend):
    name = "my-model"
    def extract(self, image_path) -> Page: ...
BACKENDS["my-model"] = MyBackend
```

A backend that returns only raw text sets `page.notes` and leaves `page.blocks` empty; the
driver reports it as "no structure" rather than scoring it. That is itself a result — it
means the model read the characters but not the table.
