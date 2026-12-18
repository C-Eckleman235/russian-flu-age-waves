#!/usr/bin/env python3
"""Fetch page images for the OCR test set from BSB (and local PDFs).

Images go to a data directory kept separate from this script. Nothing here
executes anything it downloads.

Usage:
    python fetch_pages.py <output_dir> [--set kga|all]
"""
import argparse
import json
import sys
import time
from pathlib import Path

import requests

IIIF_IMG = "https://api.digitale-sammlungen.de/iiif/image/v2/{vol}_{page:05d}"

# Test set: one table page per pandemic data year, plus two baseline years so we
# can see whether the older, coarser bracket layout breaks the model differently.
# Page numbers are IIIF canvas numbers from KGA_AGE_TABLE_INDEX.md.
KGA_PAGES = [
    # (label, volume id, canvas page, data year, expected bracket count)
    ("kga_1889_v14a_p186", "bsb11465144", 186, 1889, 10),
    ("kga_1890_v15a_p296", "bsb11465146", 296, 1890, 10),
    ("kga_1891_v16a_p186", "bsb11465148", 186, 1891, 10),
    ("kga_1892_v17a_p326", "bsb11465150", 326, 1892, 10),
    ("kga_1893_v18a_p332", "bsb11465154", 332, 1893, 10),
    ("kga_1894_v19a_p222", "bsb11465156", 222, 1894, 10),
    ("kga_1886_v11b_p120", "bsb11465138", 120, 1886, 8),
    ("kga_1885_v10b_p264", "bsb11465136", 264, 1885, 8),
]


def fetch_one(vol: str, page: int, dest: Path, max_width: int = 3000) -> dict:
    """Download one page image at a sensible width. Returns a metadata dict."""
    base = IIIF_IMG.format(vol=vol, page=page)
    info = requests.get(f"{base}/info.json", timeout=60)
    info.raise_for_status()
    meta = info.json()
    native_w, native_h = meta.get("width"), meta.get("height")

    # Ask for full size unless the native image is enormous.
    region = "full"
    size = "full" if (native_w or 0) <= max_width else f"{max_width},"
    url = f"{base}/{region}/{size}/0/default.jpg"

    r = requests.get(url, timeout=180)
    r.raise_for_status()
    dest.write_bytes(r.content)
    return {
        "volume": vol,
        "canvas_page": page,
        "native_width": native_w,
        "native_height": native_h,
        "requested_size": size,
        "bytes": len(r.content),
        "url": url,
        "file": dest.name,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("outdir", help="directory to write images into")
    ap.add_argument("--max-width", type=int, default=3000)
    args = ap.parse_args()

    out = Path(args.outdir)
    out.mkdir(parents=True, exist_ok=True)

    manifest = []
    for label, vol, page, year, brackets in KGA_PAGES:
        dest = out / f"{label}.jpg"
        if dest.exists():
            print(f"skip   {label} (already present)")
            manifest.append({"label": label, "data_year": year,
                             "expected_brackets": brackets, "file": dest.name,
                             "skipped": True})
            continue
        try:
            info = fetch_one(vol, page, dest, args.max_width)
        except Exception as exc:  # noqa: BLE001 - report and continue
            print(f"FAIL   {label}: {exc}", file=sys.stderr)
            continue
        info.update({"label": label, "data_year": year,
                     "expected_brackets": brackets})
        manifest.append(info)
        print(f"got    {label}  {info['native_width']}x{info['native_height']}"
              f"  -> {info['bytes']//1024} KB")
        time.sleep(1.0)  # be polite to BSB

    (out / "manifest.json").write_text(json.dumps(manifest, indent=2),
                                       encoding="utf-8")
    print(f"\n{len(manifest)} pages; manifest written to {out / 'manifest.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
