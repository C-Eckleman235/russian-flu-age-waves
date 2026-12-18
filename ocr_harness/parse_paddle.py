#!/usr/bin/env python3
"""Turn PaddleOCR-VL's HTML table output into KGA CityBlocks.

PaddleOCR-VL returns, per page, a JSON object whose "markdown_texts" holds HTML
with real <table> markup -- rowspan and colspan preserved. That is far better
than pipe-markdown: the hierarchical header survives, and each city's name comes
through as a single cell spanning its twelve month rows.

The column mapping is driven by the header text rather than by position, so the
same code handles the coarse 1885-88 bracket schemes and the stable ten-bracket
scheme from 1889 on, without being told which it is looking at.
"""
from __future__ import annotations

import json
import re
import unicodedata
from html.parser import HTMLParser
from pathlib import Path

from schema import (MONTHS, CityBlock, Page, BIRTH_COLS, DEATH_COLS, AGE_COLS)


# ---------------------------------------------------------------- HTML -> grid

class _TableGrab(HTMLParser):
    """Collect <table>s as lists of rows of (text, rowspan, colspan)."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tables: list[list[list[tuple[str, int, int]]]] = []
        self._tbl = None
        self._row = None
        self._cell = None
        self._span = (1, 1)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "table":
            self._tbl = []
        elif tag == "tr" and self._tbl is not None:
            self._row = []
        elif tag in ("td", "th") and self._row is not None:
            self._cell = []
            def _n(v, d=1):
                try:
                    return max(1, int(str(v).strip()))
                except Exception:
                    return d
            self._span = (_n(a.get("rowspan", 1)), _n(a.get("colspan", 1)))

    def handle_data(self, data):
        if self._cell is not None:
            self._cell.append(data)

    def handle_endtag(self, tag):
        if tag in ("td", "th") and self._cell is not None:
            txt = re.sub(r"\s+", " ", "".join(self._cell)).strip()
            self._row.append((txt, *self._span))
            self._cell = None
        elif tag == "tr" and self._row is not None:
            if self._row:
                self._tbl.append(self._row)
            self._row = None
        elif tag == "table" and self._tbl is not None:
            if self._tbl:
                self.tables.append(self._tbl)
            self._tbl = None


def expand(rows) -> list[list[str]]:
    """Expand rowspan/colspan into a dense rectangular grid."""
    grid: list[list[str | None]] = []
    pending: dict[tuple[int, int], str] = {}   # (row, col) -> text
    for r, row in enumerate(rows):
        while len(grid) <= r:
            grid.append([])
        c = 0
        for text, rs, cs in row:
            while (r, c) in pending:
                c += 1
            for dr in range(rs):
                for dc in range(cs):
                    pending[(r + dr, c + dc)] = text
            c += cs
    if not pending:
        return []
    nrows = max(r for r, _ in pending) + 1
    ncols = max(c for _, c in pending) + 1
    return [[pending.get((r, c), "") for c in range(ncols)] for r in range(nrows)]


# ------------------------------------------------------------- header mapping

def _norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9]+", "", s)


AGE_RE = re.compile(r"(\d+)\s*bis\s*(\d+)")
AGE_OPEN_RE = re.compile(r"(\d+)\s*jahr.{0,12}(uber|daruber|und daruber)", re.I)


def bracket_label(text: str) -> str | None:
    """'11 bis 20 Jahre' -> '11-20';  '80 Jahre und darüber' -> '80+'."""
    m = AGE_RE.search(text)
    if m:
        return f"{int(m.group(1))}-{int(m.group(2))}"
    t = _norm(text)
    m = re.match(r"(\d+)jahre?und(?:dar)?uber", t)
    if m:
        return f"{int(m.group(1))}+"
    return None


def header_depth(grid) -> int:
    """How many leading rows are header? The first row holding a month name ends it."""
    for i, row in enumerate(grid):
        joined = _norm(" ".join(row))
        if any(_norm(m)[:5] in joined for m in ("Januar", "Februar")):
            return i
    return min(3, len(grid))


def map_columns(grid, hdr: int) -> dict[int, str]:
    """Column index -> canonical name, decided by the stacked header text."""
    out: dict[int, str] = {}
    ncols = len(grid[0]) if grid else 0
    for c in range(ncols):
        stack = [grid[r][c] for r in range(hdr)]
        joined = " ".join(stack)
        n = _norm(joined)
        group_birth = "geburten" in n or "lebendgeborene" in n
        group_death = "todesfalle" in n
        group_age = "alterdergestorbenen" in n

        if group_age:
            # the bracket is whichever header cell parses as one
            lab = next((bracket_label(s) for s in reversed(stack)
                        if bracket_label(s)), None)
            if lab:
                # 0-1 and 1-5 are split legitimate / illegitimate on some years
                leaf = _norm(stack[-1]) if stack else ""
                suffix = ""
                if "unehel" in leaf:
                    suffix = "_illeg"
                elif "ehel" in leaf:
                    suffix = "_leg"
                out[c] = f"age_{lab.replace('-', '_').replace('+', '_plus')}{suffix}"
            continue
        if "todtgeborene" in n or "totgeborene" in n:
            out[c] = "stillborn"
        elif "verhaltnis" in n or "auf1000" in n:
            out[c] = "birth_rate_per_1000" if group_birth else "death_rate_per_1000"
        elif n.endswith("mannlich") or "mannlich" in n:
            out[c] = "born_m" if group_birth else ("died_m" if group_death else f"col{c}")
        elif "weiblich" in n:
            out[c] = "born_f" if group_birth else ("died_f" if group_death else f"col{c}")
        elif "summa" in n or "summe" in n:
            out[c] = "born_total" if group_birth else ("died_total" if group_death else f"col{c}")
    return out



# ---------------------------------------------------------------------------
# Positional column mapping, chosen by the table's own arithmetic.
#
# Reading the header does not work. The bracket captions for the single-width
# columns are printed ROTATED 90 degrees, and PaddleOCR mangles them: on the
# Berlin 1890 page "5 bis 10 Jahre" came back as "1 bis 10 Jahre", "20 bis 30"
# as "40 bis 45", and the last brackets vanished. Only the two-column captions
# ("0 bis 1 Jahr", "1 bis 5 Jahre"), which are set horizontally, survive.
#
# The header does not need to be read at all. The layout is fixed across the
# series from data year 1889, and the printed row totals SELECT it: the right
# mapping is the one where male + female = Summe for both births and deaths,
# and the twelve age cells sum to the death total. Verified on the Berlin 1890
# page, where all three identities hold exactly on every month.
LAYOUT_1889 = BIRTH_COLS + DEATH_COLS + AGE_COLS   # 20 numeric columns


def _identity_score(grid, hdr, start: int, layout: list[str]) -> tuple[int, int]:
    """How many month rows satisfy the printed identities at this offset."""
    good = rows = 0
    for r in range(hdr, len(grid)):
        row = grid[r]
        if not any(which_month(row[c]) for c in range(min(3, len(row)))):
            continue
        v = {}
        for i, name in enumerate(layout):
            c = start + i
            if c < len(row):
                n = to_num(row[c])
                if isinstance(n, (int, float)):
                    v[name] = n
        if "died_total" not in v:
            continue
        rows += 1
        hits = 0
        if v.get("born_m") is not None and v.get("born_f") is not None:
            hits += abs(v["born_m"] + v["born_f"] - v.get("born_total", -1)) < 1
        if v.get("died_m") is not None and v.get("died_f") is not None:
            hits += abs(v["died_m"] + v["died_f"] - v["died_total"]) < 1
        ages = [v[a] for a in AGE_COLS if isinstance(v.get(a), (int, float))]
        if len(ages) >= 10:
            hits += abs(sum(ages) - v["died_total"]) < 1
        good += hits
    return good, rows


def map_columns_positional(grid, hdr: int) -> dict[int, str] | None:
    """Try the fixed layout at every plausible start column; keep the offset the
    arithmetic endorses. Returns None when no offset reconciles, so the caller
    can fall back to the header-driven mapping for the older bracket schemes."""
    ncols = len(grid[0]) if grid else 0
    best, best_score = None, 0
    for start in range(1, min(6, ncols)):
        if start + len(LAYOUT_1889) > ncols + 1:
            continue
        score, rows = _identity_score(grid, hdr, start, LAYOUT_1889)
        # three identities per month row; demand most of them
        if rows and score > best_score and score >= 2 * rows:
            best, best_score = start, score
    if best is None:
        return None
    return {best + i: n for i, n in enumerate(LAYOUT_1889) if best + i < ncols}


MONTH_KEYS = {_norm(m)[:4]: m for m in MONTHS}
# The scans mix German and English spellings -- "October" for Oktober, and so
# on. A missed month silently drops a row and then the annual check fails.
MONTH_KEYS.update({
    "octo": "Oktober", "marc": "Maerz", "marz": "Maerz", "maer": "Maerz",
    "dece": "Dezember", "janu": "Januar", "febr": "Februar", "apri": "April",
    "june": "Juni", "july": "Juli", "augu": "August", "sept": "September",
    "nove": "November", "mai": "Mai", "may": "Mai",
})
MONTH_KEYS.update({_norm(a)[:4]: m for a, m in
                   (("Maerz", "Maerz"), ("Marz", "Maerz"), ("März", "Maerz"))})


def which_month(text: str) -> str | None:
    n = _norm(text)
    for k, m in MONTH_KEYS.items():
        if n.startswith(k):
            return m
    return None


NUM_RE = re.compile(r"^-?[\d.]+(?:,\d+)?$")


# Row labels that are never a city: the legitimate/illegitimate subset rows, the
# rate and percentage trailers, and the population parenthetical. Without this
# filter the subset row that closes a block gets taken as that city's name, so
# Munich and Dresden both came out as "dar. eheliche".
_NOT_A_CITY = re.compile(
    r"ehel|davon|^dar\b|promille|prozent|gestorben|einw|^jahr\b|^monat|"
    r"geburt|sterb|ueberhaupt|uberhaupt|zusammen|insgesamt", re.I)


def city_name(text: str) -> str | None:
    """A city name, or None if the label is one of the table's own row headings."""
    t = re.sub(r"[.\s+*]+$", "", (text or "").strip())
    if len(t) < 3 or not re.search(r"[A-Za-zÄÖÜäöü]{3}", t):
        return None
    if _NOT_A_CITY.search(_norm(t)) or _NOT_A_CITY.search(t):
        return None
    return t


def to_num(text: str):
    t = text.strip().replace(" ", "")
    if t in ("", ".", "-", "—", "·"):
        return None
    t = t.replace(".", "") if t.count(".") and "," in t else t
    t = t.replace(",", ".")
    try:
        v = float(t)
    except ValueError:
        return None
    return int(v) if v.is_integer() and "." not in text.replace(",", ".") else v


# Needs 5+ digits: the trailer lines say "auf je 1000 Einw.", which is not a
# population. The smallest city in the series is still tens of thousands.
POP_RE = re.compile(r"(\d[\d\s.']{4,})\s*(?:einw|ew)\b", re.I)

def _pop(text):
    m = POP_RE.search(text)
    if not m:
        return None
    v = int(re.sub(r"\D", "", m.group(1)))
    return v if v >= 10000 else None


def parse_page(path: Path, label: str = "", data_year: int | None = None) -> Page:
    raw = Path(path).read_text(encoding="utf-8")
    try:
        html = json.loads(raw).get("markdown_texts", raw)
    except json.JSONDecodeError:
        html = raw

    g = _TableGrab(); g.feed(html)
    page = Page(label=label or Path(path).stem, source_file=str(path),
                backend="paddleocr-vl")
    page.notes = f"{len(g.tables)} table(s)"

    for rows in g.tables:
        grid = expand(rows)
        if len(grid) < 6:
            continue
        hdr = header_depth(grid)
        if hdr == 0:
            continue
        cols = map_columns_positional(grid, hdr) or map_columns(grid, hdr)
        if not any(v.startswith("age_") for v in cols.values()):
            continue   # not an age table (the facing cause-of-death page)

        # Segmentation is driven by the MONTH SEQUENCE, not by the city name.
        #
        # The city name shares one spanning cell with the population, and
        # PaddleOCR hands the name to some rows of the block and the population
        # to others. Keying blocks by name therefore split a single city in two
        # -- Berlin's January-July landed under "?" and August-December under
        # "Berlin." -- and neither half held twelve months, so every
        # months-against-annual check on the page failed.
        #
        # Each city block is twelve consecutive months, so a month that is
        # already in the current block means a new city has started. That rule
        # reads only the month column, which OCRs reliably, and needs neither
        # the name nor the annual label (both of which vary).
        POPCELL = re.compile(r"^\(?\s*[\d\s.']{4,}\s*Einw", re.I)
        blocks: list[CityBlock] = []
        cur: CityBlock | None = None

        def start() -> CityBlock:
            b = CityBlock(city="?", data_year=data_year)
            blocks.append(b)
            return b

        for r in range(hdr, len(grid)):
            row = grid[r]
            lead = " ".join(row[:2])
            nlead = _norm(lead)
            month = next((which_month(row[c]) for c in range(min(3, len(row)))
                          if which_month(row[c])), None)
            # "dar. eheliche" repeats the year label but holds only the
            # legitimate subset. Tested first, or it overwrites the real annual
            # row and every twelve-months-against-the-total check then fails.
            # The row reads "Jahr 1890...... | dar. eheliche", so "dar" is NOT at
            # the start of the label. Requiring startswith() let this row through
            # as the annual row, overwriting the real annual figures with the
            # legitimate-births-only subset -- which failed every
            # twelve-months-against-the-annual-total check on the page.
            subset = "ehel" in nlead and ("dar" in nlead or "davon" in nlead)
            is_annual = (not subset) and bool(re.search(r"jahr\s*1[89]\d{2}", lead, re.I))

            if month:
                if cur is None or month in cur.months:
                    cur = start()
            elif is_annual:
                if cur is None:
                    cur = start()
            else:
                # A row with neither a month nor the annual label: a stray name
                # or caption. Name the current block if it still lacks one, but
                # never open a block on it -- doing so is what fragmented pages.
                if cur is not None and cur.city == "?":
                    nm = city_name(lead)
                    if nm and not POPCELL.match(nm):
                        cur.city = nm
                continue

            # Name and population can arrive on any row of the block.
            if cur.city == "?":
                for c in range(min(2, len(row))):
                    cell = row[c].strip()
                    if which_month(cell) or POPCELL.match(cell):
                        continue
                    nm = city_name(cell)
                    if nm:
                        cur.city = nm; break
            if cur.population is None:
                cur.population = _pop(lead)

            if month:
                cur.months[month] = {n: to_num(row[c]) for c, n in cols.items()
                                     if c < len(row)}
            else:
                # Pick the shift that best reproduces the months' column sums.
                # The annual row usually loses one label cell relative to the
                # month rows, but not on every page, so it is measured per block
                # rather than hard-coded.
                sums = {n: sum(v for m in cur.months.values()
                               if isinstance(v := m.get(n), (int, float)))
                        for n in cols.values()}
                best, best_err = None, None
                for shift in (0, -1, 1):
                    cand = {n: to_num(row[c + shift]) for c, n in cols.items()
                            if 0 <= c + shift < len(row)}
                    err = sum(abs(cand[n] - sums[n]) for n in cand
                              if isinstance(cand.get(n), (int, float)) and sums.get(n))
                    hits = sum(1 for n in cand if isinstance(cand.get(n), (int, float)))
                    if hits and (best_err is None or err < best_err):
                        best, best_err = cand, err
                cur.annual = best or {}

        page.blocks.extend(b for b in blocks if b.months)
    return page


if __name__ == "__main__":
    import sys
    p = parse_page(Path(sys.argv[1]))
    print(f"{p.label}: {len(p.blocks)} block(s) — {p.notes}")
    for b in p.blocks:
        print(f"  {b.city:20} pop={b.population} months={len(b.months)} "
              f"annual={'yes' if b.annual else 'no'} cols={len(next(iter(b.months.values()),{}))}")
