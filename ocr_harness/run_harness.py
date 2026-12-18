#!/usr/bin/env python3
"""Run a backend over the test pages and score it against the printed totals.

Usage:
    python run_harness.py --backend json --json-dir ground_truth
    python run_harness.py --backend paddleocr-vl --images "../Downloaded Sources/page_images"
"""
import argparse
import json
import sys
import traceback
from pathlib import Path

from backends import BACKENDS, page_to_dict
from validate import score_page, triangulate


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--backend", required=True, choices=sorted(BACKENDS))
    ap.add_argument("--images", default="../Downloaded Sources/page_images")
    ap.add_argument("--json-dir", default="ground_truth")
    ap.add_argument("--only", help="run just this page label")
    ap.add_argument("--save", help="directory to save extractions into")
    args = ap.parse_args()

    cls = BACKENDS[args.backend]
    backend = cls(Path(args.json_dir)) if args.backend == "json" else cls()
    if not getattr(backend, "available", False):
        print(f"backend '{args.backend}' is not installed or not importable",
              file=sys.stderr)
        return 2

    images = sorted(Path(args.images).glob("*.jpg"))
    if args.only:
        images = [p for p in images if p.stem == args.only]
    if not images:
        print("no images found", file=sys.stderr)
        return 2

    results = []
    for img in images:
        print(f"\n=== {img.stem}  [{backend.name}] ===")
        try:
            page = backend.extract(img)
        except FileNotFoundError as exc:
            print(f"  skipped: {exc}")
            continue
        except Exception:
            print("  FAILED:")
            traceback.print_exc()
            continue

        if args.save:
            d = Path(args.save); d.mkdir(parents=True, exist_ok=True)
            (d / f"{img.stem}.json").write_text(
                json.dumps(page_to_dict(page), indent=2), encoding="utf-8")

        if not page.blocks:
            print("  no structured blocks returned; raw output only "
                  f"({len(page.notes)} chars)")
            results.append({"page": img.stem, "structured": False})
            continue

        s = score_page(page)
        print(s.summary())
        tri = triangulate(page, s)
        if tri:
            print("triangulated to a single cell:")
            for t in tri:
                print(f"  {t}")
        results.append({"page": img.stem, "structured": True,
                        "checks": len(s.checks), "passed": s.passed,
                        "rate": round(s.rate, 4),
                        "cells_total": s.cells_total,
                        "cells_covered": s.cells_covered})

    print("\n==== summary ====")
    scored = [r for r in results if r.get("structured")]
    if scored:
        tp = sum(r["passed"] for r in scored)
        tc = sum(r["checks"] for r in scored)
        print(f"{len(scored)} page(s) scored: {tp}/{tc} checks passed "
              f"({tp/tc*100:.1f}%)" if tc else "no checks run")
    print(f"{len(results)-len(scored)} page(s) returned no structure")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
