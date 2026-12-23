"""KGA foreign weekly table -> one dated weekly series per city (all-age deaths, deaths under 1, births).
Writes data/foreign_weekly.csv. Computes no excess and dates no waves."""
import collections, datetime as dt, glob, json, os, re, statistics as st, sys
import csv
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import weekly_parse as W
DIRS = ("weekly_german", "weekly_foreign", "weekly_retarget", "weekly_offseason", "weekly_backlog")
MON = {"jan": 1, "feb": 2, "mar": 3, "mrz": 3, "apr": 4, "mai": 5, "jun": 6, "jul": 7, "aug": 8, "sep": 9, "okt": 10, "oct": 10, "ott": 10, "nov": 11, "dez": 12, "dec": 12}
def mon(s): return MON.get(s.lower().replace("ä", "a").replace("ſ", "s")[:3])
def d8(y, m, d):
    try: return dt.date(y, m, d)
    except (ValueError, TypeError): return None

def caption_end(t, year):
    """Saturday that ends the nominal week, or None."""
    m = W.CAP_FOR.search(t)
    zone = t[max(0, m.start() - 120): m.end() + 160]
    for x in re.finditer(r"(?:[bd]is|[—–-])\s*(\d{1,2})\W{0,3}([A-Za-zäſ]{3,10})\W{0,3}(1\d{3})?", zone):
        for y in (int(x[3]) if x[3] else year, year, year - 1):
            e = d8(y, mon(x[2]), int(x[1]))
            if e and e.weekday() == 5 and abs(e.year - year) <= 1: return e
    return None

def pages():
    seen = {}
    for d in DIRS:
        for f in glob.glob(os.path.join(HERE, "runs", d, "*.md")): seen.setdefault(os.path.basename(f), f)
    out = []
    for b, f in seen.items():
        t = json.load(open(f, encoding="utf-8")); t = t.get("markdown_texts", "") if isinstance(t, dict) else t
        if not W.CAP_FOR.search(t): continue
        rows = [r for r in W.parse_page(f) if r.series == "foreign"]
        if len(rows) < 8: continue
        y, v, p = re.match(r"(\d{4})_bsb(\d+)_(\d+)", b).groups(); out.append([int(v), int(p), b, caption_end(t, int(y)), rows])
    return sorted(out, key=lambda z: (z[0], z[1]))

# OCR misreads found by comparing flagged cells with the scans: (page, city) -> deaths under 1 as printed
FIX = {("1890_bsb11465145_327.md", "St Petersburg"): 109, ("1892_bsb11465149_407.md", "Paris"): 102}

def note_date(note, end):
    x = re.match(r"(\d{1,2})\W{0,3}([A-Za-zäſ]{3,10})", note or "")
    if not x: return None
    c = [e for y in (end.year - 1, end.year, end.year + 1) if (e := d8(y, mon(x[2]), int(x[1])))]
    e = min(c, key=lambda e: abs((e - end).days), default=None)
    return e if e and abs((e - end).days) <= 100 else None

def build():
    P = pages(); lost = [p[2] for p in P if p[3] is None]; T = collections.defaultdict(dict); stat = collections.Counter()
    pops = collections.defaultdict(list)          # every population printed for a city, by week
    for *_, end, rows in P:
        for r in rows:
            if end and r.population: pops[r.city].append((end, r.population))
    claimed = collections.defaultdict(set)        # weeks each city's rows say they cover
    for *_, end, rows in P:
        for r in rows:
            e = end and (note_date(r.partial_note, end) if r.partial_note else end)
            if e: claimed[r.city].add(round((e - dt.date(1887, 1, 1)).days / 7))
    for v, p, b, end, rows in P:
        if end is None: continue
        for r in rows:
            r.deaths_u1 = FIX.get((b, r.city), r.deaths_u1)
            stat["rows"] += 1; e = note_date(r.partial_note, end) if r.partial_note else end
            if e is None: stat["bad note date"] += 1; continue
            k = round((e - dt.date(1887, 1, 1)).days / 7)
            if r.deaths is None or not r.rate or not r.population: state = "blank"
            else:       # the rate may still use the population printed up to a year before or after
                near = {q for d, q in pops[r.city] if abs((d - end).days) <= 365} | {r.population}
                fits = any(abs(r.deaths / q * 52000 - r.rate) <= max(.35, .02 * r.rate) for q in near)
                state = "ok" if fits and (r.deaths_u1 is None or r.deaths_u1 <= r.deaths) else "fail"
            rank = {"ok": 2, "fail": 1, "blank": 0}; old = T[r.city].get(k)
            # same week printed twice with different counts, and the next week never printed: the date is a slip
            if old and state == "ok" == old[1] and r.deaths != old[2].deaths and k + 1 not in claimed[r.city] and e + dt.timedelta(7) <= end:
                k += 1; e += dt.timedelta(7); claimed[r.city].add(k); stat["date slip moved"] += 1; print("  moved", r.city, b, e); old = None
            if old: stat["duplicate week"] += 1
            if old is None or rank[state] > rank[old[1]]: T[r.city][k] = (e, state, r, b)
    return P, lost, T, stat

if __name__ == "__main__":
    P, lost, T, stat = build(); print("tables", len(P), "undated", lost, dict(stat))
    ends = collections.Counter(p[3] for p in P if p[3])
    miss = collections.Counter(d.year for d in {dt.date(1887, 1, 1) + dt.timedelta(7 * i) for i in range(471)} - set(ends)); print("weeks with no table, by year", dict(sorted(miss.items())))
    out = []; print(f"{'city':15}{'weeks':>6}{'blank':>6}{'checked%':>9}{'both under-1 and births':>25}{'Nov89-Feb90 weeks':>19}  verdict")
    for c in sorted(T, key=lambda c: -len(T[c])):
        S = T[c]
        if len(S) < 100: continue
        ok = [k for k in sorted(S) if S[k][1] == "ok"]; bad = sum(v[1] == "fail" for v in S.values())
        med = lambda k, f: st.median([v for j in range(k - 4, k + 5) if j != k and j in S and S[j][1] == "ok" and (v := getattr(S[j][2], f)) is not None] or [0])
        both = 0; rows = []
        for k in ok:
            e, _, r, b = S[k]; m, mb = med(k, "deaths_u1"), med(k, "births"); u = r.deaths_u1; br = r.births if isinstance(r.births, int) else None
            if u is not None and m >= 8 and (u > 3 * m or u * 3 < m): u = None          # misread cell
            if br is not None and mb and not mb / 3 <= br <= 3 * mb: br = None
            both += u is not None and br is not None; rows.append([c, e.isoformat(), k, r.population, br, r.deaths, u, b])
        pct = 100 * len(ok) / max(1, len(ok) + bad); fw = sum(dt.date(1889, 11, 1) <= S[k][0] <= dt.date(1890, 3, 1) for k in ok)
        why = (["checks"] if pct < 90 else []) + (["under-1 or births not printed"] if both < 100 else [])
        print(f"{c:15}{len(S):6}{len(S)-len(ok)-bad:6}{pct:9.1f}{both:25}{fw:19}  {'IN' if not why else 'out: ' + ', '.join(why)}")
        if pct >= 90 and both >= 100: out += rows      # London is written too, never counted
    with open(os.path.join(os.path.dirname(HERE), "data", "foreign_weekly.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow("city week_end step population births deaths deaths_u1 source_page".split()); w.writerows(out)
    print("rows written", len(out))
