"""Second pass: for each candidate page, pull the real city list from the table
subtitle, the age brackets, and whether month rows are present."""
import json, re, html, sys
from concurrent.futures import ThreadPoolExecutor
import requests

S = requests.Session(); S.headers["User-Agent"] = "research-script/1.0"
TAG = re.compile(r"<[^>]+>")
MONTHS = ["Januar", "Februar", "März", "April", "Juni", "Juli",
          "August", "September", "Oktober", "November", "Dezember"]
BRACKET = re.compile(r"(\d{1,3})\s*bis\s*(\d{1,3})\s*(?:Jahre?n?)", re.I)
OVER = re.compile(r"(\d{1,3})\s*Jahre?\s*und\s*(?:dar)?[üu]ber", re.I)
# city list follows "Aemtern zu" / "Standesbeamten zu" in the subtitle
SUB = re.compile(r"(?:Aemtern|Ämtern|Amte|Standesbeamten|Bureau[sx]?)\s*zu\s*(.{0,400})", re.S)
STOP = re.compile(r"(Monate|Beobachtung|Geborene|aufgestellt|mitgetheilt|Angaben)", re.I)
CITY = re.compile(r"[A-ZÄÖÜ][a-zäöüß]{2,}(?:\s+[ai]\.\s*[A-ZÄÖÜ]\.?)?")
NOTCITY = {"Nach", "Monate", "Angaben", "Summe", "Jahre", "Jahr", "Alter",
           "Gestorbene", "Geborene", "Lebend", "Beobachtung", "Todtgeborene",
           "Geburts", "Sterblichkeits", "Verhaltnisse", "Stadte", "Stadt",
           "Aemtern", "Bureau", "Kaiserlichen", "Gesundheitsamtes", "und",
           "Koniglichen", "Standesbeamten", "Magistrat", "Veroffentlichungen"}


def text(bsb, p):
    try:
        r = S.get(f"https://api.digitale-sammlungen.de/ocr/{bsb}/{p}", timeout=90)
        if r.status_code != 200:
            return ""
    except requests.RequestException:
        return ""
    t = html.unescape(TAG.sub(" ", r.content.decode("utf-8", "replace")))
    return re.sub(r"\s+", " ", t)


def analyse(bsb, p):
    t = text(bsb, p) + " " + text(bsb, p + 1)
    if "Sterblichkeits" not in t and "Alter der Gestorbenen" not in t:
        return None
    brs = sorted({f"{a}-{b}" for a, b in BRACKET.findall(t)} |
                 {f"{a}+" for a in OVER.findall(t)},
                 key=lambda s: int(s.split("-")[0].rstrip("+")))
    cities = []
    for m in SUB.finditer(t):
        seg = m.group(1)
        s = STOP.search(seg)
        if s:
            seg = seg[:s.start()]
        for c in CITY.findall(seg):
            c = c.strip()
            if c not in NOTCITY and c not in cities:
                cities.append(c)
    nmon = sum(1 for mo in MONTHS if mo in t)
    yrs = sorted(set(re.findall(r"im\s+Jahre?\s+(18\d\d)", t)))
    return {"page": p, "cities": cities, "brackets": brs,
            "months_found": nmon, "years": yrs}


def main():
    idx = json.load(open("kga_index.json", encoding="utf-8"))
    out = []
    for v in idx:
        jobs = [(v["bsb"], t["page"]) for t in v["tables"]]
        if not jobs:
            continue
        with ThreadPoolExecutor(5) as ex:
            res = [r for r in ex.map(lambda j: analyse(*j), jobs) if r]
        keep = [r for r in res if r["months_found"] >= 6 and len(r["brackets"]) >= 4]
        out.append({"vol": v["vol"], "year": v["year"], "bsb": v["bsb"],
                    "all": res, "monthly_age_tables": keep})
        sys.stderr.write(f"{v['vol']}: {len(keep)} confirmed monthly-age tables\n")
    json.dump(out, open("kga_refined.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("confirmed total:", sum(len(v["monthly_age_tables"]) for v in out))


if __name__ == "__main__":
    main()
