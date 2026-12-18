"""Count the weekly-table pages in the KGA volumes, so the overnight OCR job
can be priced before it is launched rather than after.

Two weekly series run through these volumes:
  A. "Sterblichkeit in deutschen Staedten mit 40000 und mehr Einwohnern"
  B. "Sterblichkeit in groesseren Staedten des Auslandes"   <- foreign cities
Neither carries an age breakdown (they give totals, under-1, and causes), so
they date the waves and control for diagnostic drift; they do not answer the
age question. That is what the monthly tables are for.
"""
import json, re, sys, time
from concurrent.futures import ThreadPoolExecutor
import requests

sys.path.insert(0, ".")
from kga_sweep import VOLUMES, SEARCH, S  # reuse the volume list and session

PHRASES = {
    "german": ['"deutschen Städten mit 40000"', '"deutschen Städten mit 40 000"',
               '"Sterblichkeit in deutschen Städten"'],
    "foreign": ['"Städten des Auslandes"', '"Sterblichkeit in größeren Städten"'],
}


def pages_for(bsb, phrase):
    try:
        r = S.get(SEARCH.format(bsb), params={"q": phrase}, timeout=90)
        if r.status_code != 200:
            return set()
        out = set()
        for res in r.json().get("resources", []):
            m = re.search(r"/canvas/(\d+)", res.get("on", ""))
            if m:
                out.add(int(m.group(1)))
        return out
    except Exception:
        return set()


def main():
    rows, totals = [], {"german": 0, "foreign": 0}
    with ThreadPoolExecutor(max_workers=6) as ex:
        for label, year, bsb in VOLUMES:
            found = {}
            for kind, phrases in PHRASES.items():
                hits = set()
                for s in ex.map(lambda p: pages_for(bsb, p), phrases):
                    hits |= s
                found[kind] = hits
                totals[kind] += len(hits)
            rows.append((label, year, bsb, len(found["german"]), len(found["foreign"]),
                         sorted(found["german"]), sorted(found["foreign"])))
            print(f"{label:7} {year}  german={len(found['german']):3}  "
                  f"foreign={len(found['foreign']):3}", flush=True)
            time.sleep(0.3)

    print(f"\nTOTAL german={totals['german']}  foreign={totals['foreign']}  "
          f"all={sum(totals.values())}")
    pan = [r for r in rows if 1889 <= r[1] <= 1895]
    print(f"Pandemic-window volumes only (data years 1889-1894): "
          f"german={sum(r[3] for r in pan)} foreign={sum(r[4] for r in pan)} "
          f"all={sum(r[3]+r[4] for r in pan)}")
    json.dump([{"vol": r[0], "year": r[1], "id": r[2],
                "german_pages": r[5], "foreign_pages": r[6]} for r in rows],
              open("kga_weekly_index.json", "w"), indent=1)
    print("wrote kga_weekly_index.json")


if __name__ == "__main__":
    main()
