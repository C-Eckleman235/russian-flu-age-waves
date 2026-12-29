"""Cut the rows with deaths by age out of page scans of The City Record.

python ocr_harness/city_record_crops.py SCANS_DIR TEXT_DIR OUT_DIR

Each scan PDF has a cover sheet, then one page per week in the order listed by city_record_pages.py. The PDF's own
text layer says where the headings are. Early pages give one strip, late pages two (a: totals, b: recent weeks).
"""
import glob
import os
import re
import sys
from concurrent.futures import ProcessPoolExecutor

import pypdfium2 as pdfium

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from city_record_pages import scan


# Pages where the heading found was too low; and the volume whose PDF holds other pages after the first.
SHIFT = {"1886-05-22": .06, "1889-08-17a": .05, "1889-12-21a": .045}
ONLY_FIRST = {"chi.095795967"}
# Pages whose text layer lacks the heading, placed by hand: top and bottom of each strip.
HAND = {"1887-06-18": [("", .17, .36)], "1888-12-29": [("a", .413, .545), ("b", .84, .93)], "1889-03-30": [("a", .398, .53), None],
        "1889-04-06": [("a", .393, .525), ("b", .83, .92)], "1889-07-06": [("a", .404, .535), None], "1889-08-10": [("a", .401, .532), None]}


def find(tp, text, pats, h):
    """Height of the first pattern found, as a fraction of the page from the top."""
    for p, shift in pats:
        for m in re.finditer(p, text, re.I):
            box = tp.get_charbox(m.start())
            if box[3] > box[1]:
                return 1 - box[1] / h + shift
    return None


def volume(job):
    pdf, txt, out = job
    vol, weeks, _ = scan(txt)
    weeks = sorted(weeks)
    d, log = pdfium.PdfDocument(pdf), []
    if len(d) != len(weeks) + 1:
        return [f"{vol}: {len(d) - 1} scans for {len(weeks)} weeks"]
    for n, (day, kind) in enumerate(weeks[:1] if vol in ONLY_FIRST else weeks, 1):
        pg = d[n]
        w, h = pg.get_size()
        tp = pg.get_textpage()
        t = tp.get_text_range()
        if kind == "early":
            y = find(tp, t, [(r"AGE\s*BY\s*Y", 0), (r"Decedents\s*,?\s*for", .035)], h)
            cuts = [("", y and y - .02, y and y + .17)]
        else:
            y = find(tp, t, [(r"Decedents\s*and\s*Met", 0), (r"Registered\s*Mortality", 0)], h)
            z = find(tp, t, [(r"Sixty\s*-?\s*five\s*Y", 0), (r"Total\s*under\s*Five", .008), (r"Under\s*One\s*Mon", .024), (r"One\s*Month\s*and", .016)], h)
            cuts = [("a", y and y + .003, y and y + .135), ("b", z and z - .045, z and z + .012)]
            if z is None and y:
                cuts[1] = ("b", y + .41, y + .51)
                log.append(f"{day} b: placed from the caption")
        cuts = [new or old for new, old in zip(HAND.get(str(day), cuts), cuts)]
        for s, a, b in cuts:
            if a is None:
                log.append(f"{day} {kind} {s}: heading not found")
                continue
            m = SHIFT.get(f"{day}{s}", 0)
            a, b = max(a - m, 0), min(b - m, 1)
            im = pg.render(scale=3300 / w, grayscale=True, crop=(.07 * w, (1 - b) * h, .01 * w, a * h)).to_pil()
            im.save(os.path.join(out, f"{kind[0].upper()}_{day}{s}.png"), optimize=True)
    return log


if __name__ == "__main__":
    scans, texts, out = sys.argv[1:4]
    T = {re.search(r"2027/(chi\.\d+)", open(f, encoding="utf-8", errors="replace").read(4000)).group(1): f
         for f in glob.glob(os.path.join(texts, "*.txt"))}
    jobs = []
    for f in sorted(glob.glob(os.path.join(scans, "*.pdf"))):
        vol = re.search(r"chi\.\d+", pdfium.PdfDocument(f)[0].get_textpage().get_text_range()).group(0)
        jobs.append((f, T[vol], out))
    with ProcessPoolExecutor(4) as ex:
        for log in ex.map(volume, jobs):
            print(*log, sep="\n", end="\n" if log else "")
    print(len(os.listdir(out)), "strips")
