#!/usr/bin/env python3
"""The KGA 'Geburts- und Sterblichkeits-Verhaeltnisse' table schema.

One page carries several city blocks. Each block is 12 monthly rows followed by
an annual total row ('Jahr NNNN') and a legitimacy-share row ('dar. eheliche'),
which we ignore. The city's population is printed in the left margin.

Verified against bsb11465146 canvas 296 (printed p. 276, data year 1890):
Berlin, Muenchen, Dresden, Hamburg.
"""
from dataclasses import dataclass, field

MONTHS = ["Januar", "Februar", "Maerz", "April", "Mai", "Juni",
          "Juli", "August", "September", "Oktober", "November", "Dezember"]

# Column order, left to right, as printed.
BIRTH_COLS = ["born_m", "born_f", "born_total", "stillborn"]
DEATH_COLS = ["died_m", "died_f", "died_total", "death_rate_per_1000"]

# 'Alter der Gestorbenen'. The first two brackets are split legitimate /
# illegitimate, so there are 12 numeric columns for 10 age brackets.
AGE_COLS = ["age_0_1_leg", "age_0_1_illeg", "age_1_5_leg", "age_1_5_illeg",
            "age_5_10", "age_10_15", "age_15_20", "age_20_30",
            "age_30_40", "age_40_60", "age_60_80", "age_80_plus"]

AGE_BRACKETS_10 = ["0-1", "1-5", "5-10", "10-15", "15-20",
                   "20-30", "30-40", "40-60", "60-80", "80+"]

ALL_COLS = BIRTH_COLS + DEATH_COLS + AGE_COLS


@dataclass
class CityBlock:
    """One city's block on one page."""
    city: str
    population: int | None = None
    data_year: int | None = None
    # month name -> {column: value}
    months: dict[str, dict[str, float | None]] = field(default_factory=dict)
    # the printed 'Jahr NNNN' row
    annual: dict[str, float | None] = field(default_factory=dict)

    def monthly_sum(self, col: str) -> float | None:
        vals = [self.months.get(m, {}).get(col) for m in MONTHS]
        if any(v is None for v in vals) or len(vals) != 12:
            return None
        return sum(vals)


@dataclass
class Page:
    label: str
    source_file: str
    blocks: list[CityBlock] = field(default_factory=list)
    backend: str = ""
    notes: str = ""


_DAYS_IN_MONTH = {"Januar": 31, "Februar": 28, "Maerz": 31, "April": 30,
                  "Mai": 31, "Juni": 30, "Juli": 31, "August": 31,
                  "September": 30, "Oktober": 31, "November": 30,
                  "Dezember": 31}


def _month_pops(block, model: str) -> dict[str, float]:
    out = {}
    for m, row in block.months.items():
        d = row.get("died_total")
        r = row.get("death_rate_per_1000")
        if not isinstance(d, (int, float)) or not isinstance(r, (int, float)):
            continue
        if r <= 0 or d <= 0:
            continue
        if model == "days":
            out[m] = d / r * 1000 * 365 / _DAYS_IN_MONTH.get(m, 30)
        else:
            out[m] = d / r * 12000
    return out


def _cv(vals) -> float:
    n = len(vals)
    if n < 3:
        return float("inf")
    mean = sum(vals) / n
    if mean <= 0:
        return float("inf")
    var = sum((v - mean) ** 2 for v in vals) / n
    return (var ** 0.5) / mean


def rate_model(block) -> str | None:
    """Which annualisation convention this city's compiler used.

    Inverting the printed rate recovers the month's denominator, but only if
    you annualise the way the compiler did. Two conventions appear in the
    series: weighting by the month's actual length, and treating every month
    as a twelfth of the year. They differ by up to 3 per cent, which is large
    next to the 0.1 per cent scatter of the right one -- so the choice can be
    made from the data, by taking whichever gives a smoother population.
    """
    best, best_cv = None, float("inf")
    for model in ("days", "uniform"):
        cv = _cv(list(_month_pops(block, model).values()))
        if cv < best_cv:
            best, best_cv = model, cv
    return best if best_cv < 0.05 else None


def implied_populations(block) -> dict[str, float]:
    """Each month's denominator, recovered by inverting the printed rate."""
    model = rate_model(block)
    if model is None:
        return {}
    return _month_pops(block, model)


def recovered_population(block) -> float | None:
    """The block's mid-year population.

    Prefers the annual row, which uses the printed mid-year population with no
    day-count convention involved at all; otherwise the median of the monthly
    implied values, which brackets the same number.
    """
    d = block.annual.get("died_total")
    r = block.annual.get("death_rate_per_1000")
    if isinstance(d, (int, float)) and isinstance(r, (int, float)) and r > 0:
        return d / r * 1000
    vals = sorted(implied_populations(block).values())
    if not vals:
        return None
    n = len(vals)
    return vals[n // 2] if n % 2 else (vals[n // 2 - 1] + vals[n // 2]) / 2
