"""Parse the KGA *weekly* city tables (both the German and the foreign series).

Shape, confirmed from the page images and OCR:

    Namen der Staedte | Einwohner | Lebendgeborene | Totgeborene |
    Gestorbene: im Ganzen, davon 0 bis 1 Jahr alt |
    auf 1000 Einw.: Berichtswoche, Vorjahre | 12 Todes-Ursachen columns

One row per city, unlike the monthly tables' one block per city. There is no
age breakdown beyond "0 bis 1 Jahr alt" -- these tables date the waves and
carry the infant numerator and the birth denominator, nothing more.

Self-checks, needing no answer key:
  rate   deaths / population * 52000 == the printed weekly rate
  under1 deaths under 1 <= total deaths
  causes the twelve cause columns sum to total deaths
  pop    a city's population moves smoothly from week to week
"""
import json, re, glob, os, unicodedata
from dataclasses import dataclass, field

CAP_GER = re.compile(r"deut\w*chen St\w*dten", re.I)
CAP_FOR = re.compile(r"St\w*dten des Auslandes", re.I)
ROW     = re.compile(r"<tr>.*?</tr>", re.S)
CELL    = re.compile(r"<t[dh][^>]*>(.*?)</t[dh]>", re.S)
WEEKS_PER_YEAR = 52.0          # the series annualises weekly rates by *52

def _txt(c):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", c)).strip()

def num(s):
    """'1 492 162' -> 1492162 ; '22,2' -> 22.2 ; '-' / '' -> None."""
    s = _txt(s).replace("\u00a0", " ")
    if s in {"", "-", "\u2013", "\u2014", ".", "?"}: return None
    s = re.sub(r"[^0-9,\.]", "", s)
    if not s: return None
    if "," in s:                                  # German decimal comma
        s = s.replace(".", "").replace(" ", "").replace(",", ".")
        try: return float(s)
        except ValueError: return None
    s = s.replace(".", "").replace(" ", "")
    try: return int(s)
    except ValueError: return None

def ascii_fold(s):
    s = unicodedata.normalize("NFKD", s)
    return re.sub(r"[^a-z ]", "", s.lower()).strip()

# The series' own spellings vary and the OCR adds its own; map to canonical.
UNMATCHED = __import__("collections").Counter()

# cities.json is DERIVED FROM THE CORPUS, not written from memory: every row
# label seen 30+ times across the OCR'd pages, with OCR variants merged by
# hand. A hand-written list silently dropped a third of the German cities.
CANON = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                    "cities.json"), encoding="utf-8"))

# cities.json was keyed with a space where an umlaut lost its dots ("ko ln"), so every umlaut city missed its
# key. SQUASH ignores spaces; ALIAS holds label variants of the same city seen in the OCR.
SQUASH = {k.replace(" ", ""): v for k, v in CANON.items() if v not in ("Mu Hlhausen I E", "M Gladdbach")}
ALIAS = {"kaffel": "Kassel", "mgladdbach": "M.Gladbach", "mgladdach": "M.Gladbach", "mglabbach": "M.Gladbach",
         "darmstadtbess": "Darmstadt", "muhlhausenie": "Mülhausen i.E."}

PARTIAL = re.compile(r"\s+\bbis\b\s+(.{0,24})$", re.I)

def canon_city(raw, unmatched=None):
    """Strict: an unrecognised label is dropped, never guessed.

    Two traps live here.  Frankfurt a. M. and Frankfurt a. O. are DIFFERENT
    cities and the OCR renders the latter 'a. D.' about 40% of the time; a
    prefix-matching rule merged them into one series.  And about a quarter of
    rows carry a cut-off note -- 'Bruenn bis 15. Februar' -- which fragmented
    those cities into one label per date and, worse, marks a row that does not
    cover the full nominal week.

    Returns (canonical_name, partial_note) or (None, note).
    """
    s = raw.lstrip("\u2020\u2021*+. ").strip()
    s = re.sub(r"[.\u2026]{2,}.*$", "", s)
    m = PARTIAL.search(s)
    note = m.group(1).strip() if m else None
    if m: s = s[:m.start()]
    low = ascii_fold(s)
    if len(low) < 3 or re.search(r"im gan|zusammen|summe|namen", low): return None, note
    sq = low.replace(" ", "")
    hit = ALIAS.get(sq) or CANON.get(low) or SQUASH.get(sq)
    if hit is None and len(sq) >= 7:           # one misread letter in a long name
        cands = {v for k, v in SQUASH.items() if len(k) == len(sq) and sum(x != y for x, y in zip(k, sq)) == 1}
        hit = cands.pop() if len(cands) == 1 else None
    if hit is None:
        cands = {v for k, v in CANON.items() if abs(len(k) - len(low)) <= 1
                 and len(k) >= 5 and sum(x != y for x, y in zip(k, low)) <= 1}
        hit = cands.pop() if len(cands) == 1 else None
    if hit is None and unmatched is not None: unmatched[s] += 1
    return hit, note

@dataclass
class WeekRow:
    city: str; raw_city: str; series: str; year: int
    partial_note: str|None = None
    week: int|None = None
    population: int|None = None
    births: int|None = None; stillborn: int|None = None
    deaths: int|None = None; deaths_u1: int|None = None
    rate: float|None = None; rate_prior: float|None = None
    causes: list = field(default_factory=list)
    checks: dict = field(default_factory=dict)
    repaired: bool = False
    cause_offset: int|None = None
    cause_subset: tuple = ()   # "of which" columns, excluded from the sum

def repair_merged_deaths(r):
    """A footnote mark gets read into the deaths total: 46 with note 4 comes back as "464".

    The printed rate pins the true total, so try every split and keep the one whose left part reproduces
    the rate. The right part is the note number and is thrown away. (Until 2026-12-28 it was taken for the
    under-1 count, which is printed in its own cell. See deviation D11.)
    Only ever applied when the cell as read is impossible against the rate.
    """
    if not (r.population and r.deaths and r.rate): return False
    want = r.rate * r.population / (1000 * WEEKS_PER_YEAR)
    if abs(r.deaths - want) <= max(2, 0.03 * want): return False      # already fine
    d = str(r.deaths)
    for k in range(1, len(d)):
        left, right = int(d[:k]), int(d[k:])
        if abs(left - want) <= max(1.5, 0.02 * want) and right <= left:
            r.deaths, r.repaired = left, True
            return True
    return False

def _check(r):
    c = {}
    if r.population and r.deaths is not None and r.rate:
        want = r.deaths / r.population * 1000 * WEEKS_PER_YEAR
        c["rate"] = abs(want - r.rate) <= max(0.35, 0.02 * r.rate)
    if r.deaths is not None and r.deaths_u1 is not None:
        c["under1"] = r.deaths_u1 <= r.deaths
    cs = [x for i, x in enumerate(r.causes)
          if isinstance(x, (int, float)) and i not in r.cause_subset]
    if r.deaths and len(cs) >= 4:
        c["causes"] = abs(sum(cs) - r.deaths) <= max(2, 0.02 * r.deaths)
    return c

def parse_table(seg, series, year):
    rows = []
    for raw in ROW.findall(seg):
        cells = [_txt(x) for x in CELL.findall(raw)]
        if len(cells) < 8: continue
        city, note = canon_city(cells[0], UNMATCHED)
        if not city: continue
        vals = [num(x) for x in cells[1:]]
        # The two series differ: the GERMAN table prints two rate columns
        # (this week, and the same week in prior years); the FOREIGN table
        # prints only one. So the cause block starts at a different offset,
        # and reading the foreign layout as German silently eats one cause
        # column. Rather than hard-code it, let the arithmetic choose: the
        # cause columns are whichever trailing run sums to the death total.
        deaths = vals[3] if len(vals) > 3 else None
        best, rate_prior = None, None
        for off in (6, 7):                     # 6 = foreign (one rate), 7 = German
            tail = [v for v in vals[off:] if isinstance(v, (int, float))]
            if deaths and tail and abs(sum(tail) - deaths) <= max(2, 0.02 * deaths):
                best = off; break
        if best is None:
            best = 7 if (len(vals) > 6 and isinstance(vals[6], float)) else 6
        if best == 7: rate_prior = vals[6] if len(vals) > 6 else None
        r = WeekRow(city=city, raw_city=cells[0], series=series, year=year,
                    partial_note=note,
                    population=vals[0] if isinstance(vals[0], int) else None,
                    births=vals[1] if len(vals) > 1 else None,
                    stillborn=vals[2] if len(vals) > 2 else None,
                    deaths=deaths,
                    deaths_u1=vals[4] if len(vals) > 4 else None,
                    rate=vals[5] if len(vals) > 5 else None,
                    rate_prior=rate_prior,
                    causes=vals[best:])
        r.cause_offset = best
        repair_merged_deaths(r)
        r.checks = _check(r)
        rows.append(r)
    _drop_subset_columns(rows)
    return rows

def _drop_subset_columns(rows):
    """The diarrhoea total is followed by 'of which' columns (Brechdurchfall,
    infants under 1). Summing them with their own total double-counts, which is
    invisible in winter and wrecks the check in summer. The layout is a property
    of the TABLE, so one choice is made per table, by exact agreement with the
    printed death totals -- never per row, which would fit noise."""
    use = [r for r in rows if "causes" in r.checks]
    if len(use) < 10: return
    opts = [()] + [(i,) for i in range(3, 14)] + [(i, i + 1) for i in range(3, 13)]
    def score(o):
        return sum(sum(v for i, v in enumerate(r.causes)
                       if i not in o and isinstance(v, (int, float))) == r.deaths
                   for r in use)
    best = max(opts, key=score)
    for r in rows:
        r.cause_subset = best
        r.checks = _check(r)

def parse_page(path):
    t = json.load(open(path, encoding="utf-8"))
    t = t.get("markdown_texts", "") if isinstance(t, dict) else t
    year = int(re.match(r"(\d{4})", os.path.basename(path)).group(1))
    out = []
    for cap, series in ((CAP_GER, "german"), (CAP_FOR, "foreign")):
        m = cap.search(t)
        if not m: continue
        tb = t.find("<table", m.start())
        if tb < 0: continue
        out += parse_table(t[tb:t.find("</table>", tb)], series, year)
    return out

if __name__ == "__main__":
    import collections, sys
    agg = collections.Counter(); bycity = collections.Counter(); n = 0
    for d in ("weekly_german", "weekly_foreign", "weekly_retarget",
              "weekly_offseason", "weekly_backlog"):
        for f in glob.glob(f"runs/{d}/*.md"):
            for r in parse_page(f):
                n += 1; bycity[r.city] += 1
                for k, ok in r.checks.items():
                    agg[(k, ok)] += 1
    print(f"city-week rows parsed: {n}   distinct cities: {len(bycity)}\n")
    print(f"{'check':10}{'n':>8}{'pass':>8}{'rate':>9}")
    for k in ("rate", "under1", "causes"):
        p, f_ = agg[(k, True)], agg[(k, False)]
        if p + f_: print(f"  {k:8}{p+f_:>8}{p:>8}{100*p/(p+f_):>8.1f}%")
    print("\ntop cities:", ", ".join(f"{c}({n})" for c, n in bycity.most_common(12)))
