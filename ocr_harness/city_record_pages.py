"""List the pages of a HathiTrust text file of The City Record that hold the weekly table of deaths by age.

python ocr_harness/city_record_pages.py FILE.txt HATHI_ID
"""
import datetime as D
import re
import sys

t = open(sys.argv[1], encoding="utf-8", errors="replace").read()
M = "jan feb mar apr may jun jul aug sep oct nov dec".split()
seen, bad = {}, []
for p in re.split(r"\n(?=## p\. )", t)[1:]:
    z = re.sub(r"[^a-z0-9]", "", p.lower())
    if not ("agesofdecedents" in z and "agebyyears" in z):
        continue
    seq = int(re.match(r"## p\. .*?\(#(\d+)\)", p).group(1))
    q = re.sub(r"\s+", " ", p)
    m = re.search(r"ACTUAL MORTALITY for the week ending ([A-Za-z]+)\.? (\d+), ?(\d{4})", q)
    if not m or m.group(1)[:3].lower() not in M:
        bad.append(seq)
        continue
    w = D.date(int(m.group(3)), M.index(m.group(1)[:3].lower()) + 1, int(m.group(2)))
    r = re.search(r"mortality for the week ending [^.]*?, was ([\d,]+)", q, re.I)
    # could the text alone do? look for the 15 ages from 5 to 70+ on one line
    runs = max((len(re.findall(r"\d+", l)) for l in p.splitlines() if re.fullmatch(r"[\d\s.]+", l)), default=0)
    seen.setdefault(w, []).append((seq, r and r.group(1), runs))
prev = None
for w in sorted(seen):
    gap = f"  <-- {(w - prev).days} days after the last" if prev and (w - prev).days != 7 else ""
    print(w, w.strftime("%a"), seen[w], gap)
    prev = w
print(len(seen), "weeks; date unread on pages", bad)
print("first scan of each week:", ",".join(str(min(seen[w])[0]) for w in sorted(seen)))
if len(sys.argv) > 2:
    for w in sorted(seen):
        print(f"- [ ] [{w}](https://babel.hathitrust.org/cgi/pt?id={sys.argv[2]}&seq={min(seen[w])[0]})")
