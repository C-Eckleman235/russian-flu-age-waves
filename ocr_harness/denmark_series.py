"""Danish deaths by age (PandemiX daily file) -> weekly and monthly counts on our six bands.

Stillbirths are dropped. "No age" is kept as its own column on purpose: it falls from about
2,800 to 620 a year on 1 January 1892 while age 0 rises by the same amount, so before 1892 it
is mostly infants. How to treat that is a logged decision (prereg/deviations.md), not
something to bury in here. Counts only; this script computes no excess.
"""
import collections, csv, datetime as dt, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, "Downloaded Sources", "pandemix", "entire.csv")
OUT = os.path.join(ROOT, "Downloaded Sources", "pandemix", "derived")
B = {"0_1": ["0"], "1_5": ["1-4"], "5_20": ["5-9", "10-14", "15-19"],
     "20_40": ["20-24", "25-29", "30-34", "35-39"], "40_60": ["40-44", "45-49", "50-54", "55-59"],
     "60p": ["60-64", "65-69", "70-74", "75-79", "80+"]}
COLS = list(B) + ["no_age", "total"]

def main():
    W = collections.defaultdict(collections.Counter); M = collections.defaultdict(collections.Counter)
    for r in csv.DictReader(open(SRC, encoding="utf-8-sig")):
        d = dt.date.fromisoformat(r["Date"])
        if not 1884 <= d.year <= 1896: continue
        n = {k: sum(int(float(r[c] or 0)) for c in cs) for k, cs in B.items()}
        n["no_age"] = int(float(r["No age"] or 0))
        n["total"] = int(float(r["Total"] or 0)) - int(float(r["Stillborn"] or 0))
        assert sum(n[k] for k in B) + n["no_age"] == n["total"], d
        w = W[(d - dt.timedelta(days=d.weekday())).isoformat()]; w.update(n); w["days"] += 1
        M[d.strftime("%Y-%m")].update(n)
    os.makedirs(OUT, exist_ok=True)
    for name, T in (("weekly", W), ("monthly", M)):
        with open(os.path.join(OUT, f"denmark_{name}.csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f); w.writerow([name[:-2]] + COLS)
            for k in sorted(T):
                if name == "weekly" and T[k]["days"] < 7: continue        # part-weeks at the ends
                w.writerow([k] + [T[k][c] for c in COLS])
        print(name, len(T), "periods; every day's ages + no-age = total less stillborn")

if __name__ == "__main__": main()
