#!/usr/bin/env python3
"""Hand-keyed ground truth for bsb11465146 canvas 296 (printed p.276, year 1890).

Read off the page image by eye. The validator is then run against it: if the
page's own printed totals do not reconcile, the transcription is wrong, not the
source. Berlin only for now -- enough to prove the harness and to give a
cell-level reference for scoring models.
"""
import json
from pathlib import Path

from schema import AGE_COLS, BIRTH_COLS, DEATH_COLS, MONTHS

COLS = BIRTH_COLS + DEATH_COLS + AGE_COLS

# Each row, left to right exactly as printed.
BERLIN = {
    "Januar":    [2268,2128,4396,144, 1641,1537,3178,24.43,  704,188,422,29,89,35,64,212,294,531,516,94],
    "Februar":   [1972,1904,3876,111, 1417,1174,2591,21.99,  639,146,358,26,77,35,46,159,216,446,368,75],
    "Maerz":     [2191,2004,4195,132, 1598,1297,2895,22.17,  759,188,395,35,82,23,49,211,235,462,381,75],
    "April":     [2142,1959,4101,119, 1516,1241,2757,21.77,  749,189,456,34,102,29,40,156,233,398,310,61],
    "Mai":       [2155,2001,4156,114, 1529,1381,2910,22.14,  891,238,460,46,79,28,35,177,198,370,331,57],
    "Juni":      [2085,1920,4005,122, 1459,1327,2786,21.86,  899,233,457,30,74,28,43,193,163,333,280,53],
    "Juli":      [2133,2104,4237,119, 1572,1368,2940,22.29, 1075,266,456,33,64,19,40,131,148,347,304,57],
    "August":    [2117,2023,4140,123, 2022,1750,3772,28.59, 1741,384,450,34,75,24,47,153,183,331,297,53],
    "September": [1874,1770,3644,110, 1366,1222,2588,20.24,  889,218,351,20,83,23,39,153,165,309,268,60],
    "Oktober":   [1980,1913,3893,110, 1211,1070,2281,17.15,  604,154,281,23,72,38,33,150,207,352,319,48],
    "November":  [2217,2128,4345,126, 1202,1040,2242,17.30,  523,144,295,18,77,37,28,159,187,372,333,69],
    "Dezember":  [2218,2220,4438,143, 1273,1180,2453,18.28,  622,180,267,31,71,23,46,175,206,375,396,61],
}
ANNUAL = [25352,24074,49426,1473, 17806,15587,33393,21.51,
          10095,2528,4648,359,945,352,510,2029,2435,4626,4103,763]

POPULATION = 1552302


def main():
    assert len(COLS) == 20, len(COLS)
    months = {}
    for m in MONTHS:
        vals = BERLIN[m]
        assert len(vals) == len(COLS), f"{m}: {len(vals)} values, expected {len(COLS)}"
        months[m] = dict(zip(COLS, vals))

    page = {
        "label": "kga_1890_v15a_p296",
        "source_file": "../Downloaded Sources/page_images/kga_1890_v15a_p296.jpg",
        "backend": "hand-keyed",
        "notes": "Berlin block only. Printed page 276, volume 15,a (1891), data year 1890.",
        "blocks": [{
            "city": "Berlin",
            "population": POPULATION,
            "data_year": 1890,
            "months": months,
            "annual": dict(zip(COLS, ANNUAL)),
        }],
    }
    out = Path("ground_truth") / "kga_1890_v15a_p296.json"
    out.write_text(json.dumps(page, indent=2), encoding="utf-8")
    print(f"wrote {out}")


if __name__ == "__main__":
    raise SystemExit(main())
