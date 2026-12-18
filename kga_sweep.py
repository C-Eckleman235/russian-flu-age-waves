"""Index the KGA Veroeffentlichungen volumes for monthly deaths-by-age-class tables.

Uses BSB/MDZ IIIF Content Search to find candidate pages cheaply, then fetches
per-page hOCR only for those pages to extract city names, data year and brackets.
"""
import json, re, sys, time, html
from concurrent.futures import ThreadPoolExecutor
import requests

VOLUMES = [
    # (data-volume label, nominal year, bsb id)
    ("10,b", 1886, "bsb11465136"),
    ("11,a", 1887, "bsb11465137"),
    ("11,b", 1887, "bsb11465138"),
    ("12,a", 1888, "bsb11465139"),
    ("12,b", 1888, "bsb11465140"),
    ("13,a", 1889, "bsb11465141"),
    ("13,b", 1889, "bsb11465142"),
    ("13,Erg", 1889, "bsb11465143"),
    ("14,a", 1890, "bsb11465144"),
    ("14,b", 1890, "bsb11465145"),
    ("15,a", 1891, "bsb11465146"),
    ("15,b", 1891, "bsb11465147"),
    ("16,a", 1892, "bsb11465148"),
    ("16,b", 1892, "bsb11465149"),
    ("17,a", 1893, "bsb11465150"),
    ("17,b", 1893, "bsb11465151"),
    ("18,a", 1894, "bsb11465154"),
    ("18,b", 1894, "bsb11465155"),
    ("19,a", 1895, "bsb11465156"),
    ("19,b", 1895, "bsb11465157"),
    ("20,a", 1896, "bsb11787801"),
    ("20,b", 1896, "bsb11787802"),
]

# Phrases that mark the monthly age-class tables. Fraktur OCR mangles V->P,
# ae-ligatures and hyphens, so several spellings are tried.
PHRASES = [
    '"Alter der Gestorbenen"',
    '"Geburts- und Sterblichkeits-Verhältnisse"',
    '"Geburts- und Sterblichkeitsverhältnisse"',
    '"Geburts- und Sterblichkeits-Perhältnisse"',
    '"Sterblichkeits-Verhältnisse der Städte"',
]

SEARCH = "https://api.digitale-sammlungen.de/iiif/services/search/v1/{}"
OCRURL = "https://api.digitale-sammlungen.de/ocr/{}/{}"

S = requests.Session()
S.headers["User-Agent"] = "research-script/1.0"


def get(url, **kw):
    for attempt in range(4):
        try:
            r = S.get(url, timeout=90, **kw)
            if r.status_code == 200:
                return r
            if r.status_code == 404:
                return None
        except requests.RequestException:
            pass
        time.sleep(1.5 * (attempt + 1))
    return None


def search_pages(bsb, phrase):
    """Return set of 1-based page numbers whose OCR matches the phrase."""
    pages, url, params = set(), SEARCH.format(bsb), {"q": phrase}
    for _ in range(20):  # paginate defensively
        r = get(url, params=params)
        if r is None:
            break
        try:
            d = json.loads(r.content.decode("utf-8", "replace"))
        except ValueError:
            break
        for res in d.get("resources", []):
            m = re.search(r"/canvas/(\d+)", res.get("on", ""))
            if m:
                pages.add(int(m.group(1)))
        nxt = d.get("next")
        if not nxt:
            break
        url, params = nxt, None
    return pages


TAG = re.compile(r"<[^>]+>")
WS = re.compile(r"[ \t ]+")


def page_text(bsb, page):
    r = get(OCRURL.format(bsb, page))
    if r is None:
        return ""
    t = html.unescape(TAG.sub(" ", r.content.decode("utf-8", "replace")))
    return WS.sub(" ", t)


TITLE = re.compile(
    r"(Geburts[-\s]*und\s+Sterblichkeits?[-\s]*(?:Ver|Per|Berh|Verh)[^\n]{0,160})",
    re.I)
YEAR = re.compile(r"im\s+Jahre?\s+(18\d\d)", re.I)
# Age bracket labels, tolerant of OCR noise around "bis"
BRACKET = re.compile(
    r"(\d{1,3})\s*(?:bis|b1s|-|–)\s*(\d{1,3})\s*(?:Jahre?n?|Lebensjahre?)", re.I)
OVER = re.compile(r"(\d{1,3})\s*Jahre?\s+und\s+(?:dar)?[üu]ber", re.I)
CITYHINT = re.compile(
    r"\b(Aachen|Altona|Barmen|Berlin|Bremen|Breslau|Brünn|Brüssel|Budapest|"
    r"Chemnitz|Christiania|Danzig|Dresden|Düsseldorf|Elberfeld|Frankfurt|"
    r"Hamburg|Hannover|Kiel|Köln|Kopenhagen|Krefeld|Leipzig|Liverpool|London|"
    r"Lübeck|Magdeburg|Mailand|Mannheim|Moskau|München|Nürnberg|Odessa|Paris|"
    r"Petersburg|Posen|Prag|Rom|Stettin|Stockholm|Strassburg|Straßburg|"
    r"Stuttgart|Triest|Turin|Warschau|Wien)\b")


def main():
    out = []
    for label, year, bsb in VOLUMES:
        pages = set()
        with ThreadPoolExecutor(5) as ex:
            for s in ex.map(lambda p: search_pages(bsb, p), PHRASES):
                pages |= s
        pages = sorted(pages)
        sys.stderr.write(f"{label} {bsb}: {len(pages)} candidate pages\n")
        sys.stderr.flush()
        if not pages:
            out.append({"vol": label, "year": year, "bsb": bsb, "pages": [], "tables": []})
            continue
        with ThreadPoolExecutor(6) as ex:
            texts = list(ex.map(lambda p: page_text(bsb, p), pages))
        tables = []
        for p, t in zip(pages, texts):
            titles = TITLE.findall(t)
            if not titles and "Alter der Gestorbenen" not in t:
                continue
            brs = [f"{a}-{b}" for a, b in BRACKET.findall(t)]
            over = [f"{a}+" for a in OVER.findall(t)]
            tables.append({
                "page": p,
                "title": (titles[0].strip()[:180] if titles else None),
                "data_years": sorted(set(YEAR.findall(t))),
                "cities": sorted(set(CITYHINT.findall(t))),
                "brackets": sorted(set(brs + over), key=lambda s: int(s.split("-")[0].rstrip("+"))),
                "has_alter_header": "Alter der Gestorbenen" in t,
            })
        out.append({"vol": label, "year": year, "bsb": bsb,
                    "pages": pages, "tables": tables})
        json.dump(out, open("kga_index.json", "w", encoding="utf-8"),
                  ensure_ascii=False, indent=1)
    json.dump(out, open("kga_index.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("volumes:", len(out), "tables:", sum(len(v["tables"]) for v in out))


if __name__ == "__main__":
    main()
