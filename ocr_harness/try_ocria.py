#!/usr/bin/env python3
"""Run OCRia-nano (LiteParse) on one page and report what came back."""
import sys, time, pathlib
from liteparse import LiteParse

img = pathlib.Path(sys.argv[1])
out = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else pathlib.Path("runs/ocria")
out.mkdir(parents=True, exist_ok=True)

p = LiteParse(output_format="markdown")
t0 = time.time()
res = p.parse(str(img))
dt = time.time() - t0

text = getattr(res, "text", None) or getattr(res, "markdown", None) or str(res)
dest = out / f"{img.stem}.md"
dest.write_text(text, encoding="utf-8")
print(f"{img.name}: {dt:.1f}s, {len(text)} chars -> {dest}")
print("--- first 1200 chars ---")
print(text[:1200])
