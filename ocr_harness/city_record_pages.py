"""Find the weekly tables of deaths by age in HathiTrust text files of The City Record.

python ocr_harness/city_record_pages.py FILE.txt [FILE.txt ...]

Two layouts: "early" (to March 1888, five-year ages, deaths that week) and "late" (from about September 1888,
broader ages, deaths registered that week). Prints one line per week: date, layout, volume id, scan numbers.
"""
import datetime as D
import re
import sys
from concurrent.futures import ProcessPoolExecutor

M = "jan feb mar apr may jun jul aug sep oct nov dec".split()
DATE = r"([A-Z][A-Za-z]{2,8})[.,;]? ?(\d{1,2})[,;.]? ?(1[8S][89]\d)"


def day(m):
    k = m.group(1)[:3].lower()
    if k not in M:
        return None
    return D.date(int(m.group(3).replace("S", "8")), M.index(k) + 1, int(m.group(2)))


def scan(path):
    t = open(path, encoding="utf-8", errors="replace").read()
    vol = re.search(r"2027/(chi\.\d+)", t[:4000]).group(1)
    weeks, unread = {}, []
    for p in re.split(r"\n(?=## p\. )", t)[1:]:
        z = re.sub(r"[^a-z0-9]", "", p.lower())
        q = re.sub(r"\s+", " ", p)
        seq = int(re.match(r"## p\. .*?\(#(\d+)\)", p).group(1))
        early = "agebyyears" in z and ("decedents" in z or "seventhdivision" in z or "70andover" in z)
        late = not early and "noonofsaturday" in z and ("decedents" in z or "25andunder45" in z)
        if not (early or late):
            continue
        pats = ([r"ACTUAL MORTALITY for the week ending " + DATE, r"mortality (?:during|for) the week ending " + DATE,
                 r"decedents, for the week ending " + DATE] if early else
                [r"REPORT FOR THE WEEK ENDING " + DATE, r"noon of Saturday, " + DATE, r"Week ending Saturday, " + DATE])
        found = [d for d in (day(m) for r in pats for m in [re.search(r, q, re.I)] if m) if d]
        if found:
            weeks.setdefault((found[0], "early" if early else "late"), []).append(seq)
        else:
            unread.append(seq)
    return vol, weeks, unread


if __name__ == "__main__":
    rows, prev = [], None
    with ProcessPoolExecutor(4) as ex:
        found = list(ex.map(scan, sys.argv[1:]))
    for vol, weeks, unread in found:
        rows += [(w, k, vol, s) for (w, k), s in weeks.items()]
        if unread:
            print("date unread:", vol, unread)
    for w, k, vol, s in sorted(rows):
        gap = "" if not prev or (w - prev).days == 7 else f"  <-- {(w - prev).days} days"
        print(w, w.strftime("%a"), k, vol, *s, gap)
        prev = w
    print(len(rows), "weeks")
