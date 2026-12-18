#!/usr/bin/env python3
"""Score a directory of OCR output against the tables' own printed totals."""
import sys, pathlib, collections
from parse_paddle import parse_page
from validate import score_page

d = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "runs/modal")
tot = pas = 0
cities = collections.Counter()
fails = []
for f in sorted(d.glob("*.md")):
    try:
        year = int(f.name[:4])
    except ValueError:
        year = None
    p = parse_page(f, data_year=year)
    s = score_page(p)
    tot += len(s.checks); pas += s.passed
    for b in p.blocks:
        cities[b.city] += 1
    bad = [c for c in s.checks if not c.ok]
    if bad:
        fails.append((f.name, len(bad), len(s.checks), bad[:3]))
    print(f"{f.name:34} {len(p.blocks)} blk  {s.passed:4}/{len(s.checks):<4} checks")

print(f"\nTOTAL {pas}/{tot} = {pas/tot*100:.2f}%" if tot else "no checks")
print(f"{len(cities)} distinct city labels over {len(list(d.glob('*.md')))} pages")
print("\npages with failures:")
for name, nb, nc, ex in fails:
    print(f"  {name}: {nb}/{nc}")
    for c in ex:
        print(f"      {getattr(c,'name','?')}: {getattr(c,'detail','')}"[:110])
