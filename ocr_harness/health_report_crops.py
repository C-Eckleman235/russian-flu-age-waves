"""Cut the week headings and the rows by age out of the weekly tables in the Board of Health's yearly reports.

python ocr_harness/health_report_crops.py REPORTS_DIR REPORT_1892.pdf OUT_DIR

Each half-year is two pairs of pages: total deaths are on the first pair, ages and sexes on the second. 1894 and 1895 are one fold-out each,
cut into four overlapping pieces. The headings and the rows wanted are joined into one picture.
"""
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import pypdfium2 as pdfium
from PIL import Image

R = "Annual_Report_of_the_Board_of_Health_of"
PAGES = [("1889", R + " (3).pdf", 61), ("1889", R + " (3).pdf", 63), ("1890", R + ".pdf", 159), ("1890", R + ".pdf", 161),
         ("1891", R + ".pdf", 533), ("1891", R + ".pdf", 535), ("1892", None, 311), ("1892", None, 313)]
FOLD = [("1894", R + " (1).pdf", 136), ("1895", R + " (2).pdf", 110)]


def cut(job):
    path, page, bands, x0, x1, out = job
    pg = pdfium.PdfDocument(path)[page - 1]
    w, h = pg.get_size()
    im = pg.render(scale=(2000 if x1 - x0 > .9 else 6400) / w, grayscale=True).to_pil()
    W, H = im.size
    parts = [im.crop((int(x0 * W), int(a * H), int(x1 * W), int(b * H))) for a, b in bands]
    o = Image.new("L", (parts[0].size[0], sum(p.size[1] for p in parts)), 255)
    y = 0
    for p in parts:
        o.paste(p, (0, y))
        y += p.size[1]
    o.save(out, optimize=True)


if __name__ == "__main__":
    reports, r1892, out = sys.argv[1:4]
    jobs = []
    for k, (year, f, p) in enumerate(PAGES):
        path = os.path.join(reports, f) if f else r1892
        for side in (0, 1):
            jobs.append((path, p + side, [(.09, .25), (.66, .90)], .03, .99, f"{out}/R_{year}_{'ab'[k % 2]}{side}_ages.png"))
    for year, f, p in FOLD:
        for q in range(4):
            jobs.append((os.path.join(reports, f), p, [(.05, .30), (.76, .98)], max(0, q * .25 - .02), min(1, q * .25 + .27), f"{out}/R_{year}_q{q}.png"))
    with ProcessPoolExecutor(4) as ex:
        list(ex.map(cut, jobs))
