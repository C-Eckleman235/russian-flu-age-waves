#!/usr/bin/env python3
"""Score an extracted KGA page against the table's own printed redundancy.

The 19th-century compilers left us four independent checks per city block:

  1. sex      : died_m + died_f == died_total   (same for births)
  2. age      : the 12 age columns sum to died_total
  3. annual   : the 12 monthly rows sum to the printed 'Jahr NNNN' row
  4. rate     : died_total / population * 1000 == the printed death rate

All four were confirmed exact on Berlin 1890 (bsb11465146 canvas 296), so a
failure is an OCR error, not a quirk of the source.

A cell that no check touches is unverified; the score reports that separately,
because 'passed every check' is not the same as 'every number is right'.
"""
from dataclasses import dataclass, field

from schema import AGE_COLS, MONTHS, Page, implied_populations

RATE_TOL = 0.02  # printed to 2 decimals, so allow rounding

_DAYS = {"Januar": 31, "Februar": 28, "Maerz": 31, "April": 30, "Mai": 31,
         "Juni": 30, "Juli": 31, "August": 31, "September": 30,
         "Oktober": 31, "November": 30, "Dezember": 31}


@dataclass
class Check:
    kind: str
    city: str
    where: str
    expected: float | None
    got: float | None
    ok: bool
    note: str = ""


@dataclass
class Score:
    checks: list[Check] = field(default_factory=list)
    cells_total: int = 0
    cells_covered: int = 0

    @property
    def passed(self) -> int:
        return sum(1 for c in self.checks if c.ok)

    @property
    def failed(self) -> list[Check]:
        return [c for c in self.checks if not c.ok]

    @property
    def rate(self) -> float:
        return self.passed / len(self.checks) if self.checks else 0.0

    def summary(self) -> str:
        cov = (self.cells_covered / self.cells_total * 100) if self.cells_total else 0
        lines = [
            f"checks passed : {self.passed}/{len(self.checks)}  ({self.rate*100:.1f}%)",
            f"cells covered : {self.cells_covered}/{self.cells_total}  ({cov:.1f}%)",
        ]
        if self.failed:
            lines.append("failures:")
            for c in self.failed[:25]:
                lines.append(f"  [{c.kind}] {c.city} {c.where}: "
                             f"expected {c.expected}, got {c.got} {c.note}")
            if len(self.failed) > 25:
                lines.append(f"  ... and {len(self.failed)-25} more")
        return "\n".join(lines)


def _num(v):
    return v if isinstance(v, (int, float)) else None


def score_page(page: Page) -> Score:
    s = Score()
    for b in page.blocks:
        pops = implied_populations(b)
        ref_pop = None
        if pops:
            vals = sorted(pops.values())
            n = len(vals)
            ref_pop = vals[n // 2] if n % 2 else (vals[n//2-1]+vals[n//2]) / 2
        rows = [(m, b.months.get(m, {})) for m in MONTHS] + [("Jahr", b.annual)]

        for label, row in rows:
            if not row:
                continue
            s.cells_total += len([v for v in row.values() if _num(v) is not None])

            # 1. sex split
            for m_col, f_col, t_col in (("born_m", "born_f", "born_total"),
                                        ("died_m", "died_f", "died_total")):
                m, f, t = _num(row.get(m_col)), _num(row.get(f_col)), _num(row.get(t_col))
                if None not in (m, f, t):
                    ok = abs((m + f) - t) < 0.5
                    s.checks.append(Check("sex", b.city, f"{label}/{t_col}", t, m + f, ok))
                    s.cells_covered += 3 if ok else 0

            # 2. age columns sum to total deaths
            ages = [_num(row.get(c)) for c in AGE_COLS]
            t = _num(row.get("died_total"))
            if t is not None and all(a is not None for a in ages):
                ok = abs(sum(ages) - t) < 0.5
                s.checks.append(Check("age", b.city, f"{label}/ages", t, sum(ages), ok))
                s.cells_covered += len(ages) if ok else 0

            # 4. death rate against the recovered denominator.
            #
            # The printed marginal population is set in small type and the OCR
            # mangles it (Berlin's 1 552 302 comes back as '1 53 302'), so it
            # cannot be the reference. Inverting the rate column recovers the
            # denominator instead, and every month of a block must agree on
            # it -- which turns the rate column into a per-month error check
            # that needs no external figure at all.
            r = _num(row.get("death_rate_per_1000"))
            if r is not None and t is not None and r > 0 and ref_pop:
                implied = pops.get(label)
                if implied is not None:
                    ok = abs(implied - ref_pop) / ref_pop <= 0.03
                    s.checks.append(Check("rate", b.city, f"{label}/rate", r,
                                          round(implied), ok,
                                          f"(implied pop vs block {round(ref_pop)})"))
                    s.cells_covered += 1 if ok else 0

        # 3. monthly rows sum to the printed annual row
        for col in b.annual:
            exp = _num(b.annual.get(col))
            if exp is None or col == "death_rate_per_1000":
                continue
            got = b.monthly_sum(col)
            if got is None:
                s.checks.append(Check("annual", b.city, col, exp, None, False,
                                      "(a monthly value is missing)"))
                continue
            ok = abs(got - exp) < 0.5
            s.checks.append(Check("annual", b.city, col, exp, got, ok))
            s.cells_covered += 12 if ok else 0

    s.cells_covered = min(s.cells_covered, s.cells_total)
    return s


def triangulate(page: Page, s: Score) -> list[str]:
    """Localise bad cells where a row check and a column check fail alike.

    If a month's age-sum is short by d and the same block's annual column check
    for column C is short by the same d, the culprit is that month's cell in
    column C. Whether the error is ours or the printer's is then settled by
    looking at the page: if the image really shows the value we recorded, the
    source itself is wrong. This happens -- see ERRATA.md.
    """
    out = []
    for b in page.blocks:
        row_fail = {c.where.split("/")[0]: (c.expected or 0) - (c.got or 0)
                    for c in s.failed if c.kind == "age" and c.city == b.city}
        col_fail = {c.where: (c.expected or 0) - (c.got or 0)
                    for c in s.failed if c.kind == "annual" and c.city == b.city}
        for month, rd in row_fail.items():
            for col, cd in col_fail.items():
                if rd == cd and rd != 0:
                    got = b.months.get(month, {}).get(col)
                    out.append(
                        f"{b.city}: {month} x {col} is off by {rd:+g} "
                        f"(recorded {got}; implied {(got or 0) + rd:g})")
    return out
