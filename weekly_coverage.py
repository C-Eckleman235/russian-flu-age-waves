"""Map which weeks of the KGA weekly tables we have OCR'd, per series.

The two series date themselves differently: the German table prints
"7. Woche vom 16. bis 22. Februar 1890." and the foreign one drops the
ordinal, "Woche vom 16. bis 22. Februar 1890."  So the week is derived from
the END date, which both print, rather than read off the ordinal.
"""
import json, glob, re, collections, datetime, unicodedata, sys

MON = [("jan",1),("feb",2),("mrz",3),("marz",3),("mar",3),("apr",4),("mai",5),
       ("jun",6),("jul",7),("aug",8),("sep",9),("okt",10),("nov",11),("dez",12)]

def _norm(s):
    return re.sub(r"[^a-z]", "", unicodedata.normalize("NFKD", s).lower())

def month(s):
    """Umlaut- and mojibake-proof. 'Maerz', 'M\ufffdrz', 'Mrz' all give 3."""
    if not s: return None
    n = _norm(s)
    for k, v in MON:
        if n.startswith(k) or (len(n) >= 3 and k.startswith(n[:3])): return v
    return 3 if n.startswith("m") else None

WEEK = re.compile(r"(?:(\d{1,2})\.\s*)?Woche\s+vom\s+(\d{1,2})\.?\s*(\S{3,9})?\.?\s*"
                  r"(?:bis|b1s)\s*(\d{1,2})\.?\s*(\S{3,9})\.?\s*(18\d\d)", re.I)
GERMAN  = re.compile(r"deut\w*chen St\w*dten", re.I)
SEASON  = set(range(1, 18)) | set(range(44, 53))     # Nov-Apr

def scan(dirs=("weekly_german", "weekly_foreign", "weekly_retarget",
               "weekly_offseason", "weekly_backlog")):
    have = collections.defaultdict(set)
    for d in dirs:
        for f in glob.glob(f"ocr_harness/runs/{d}/*.md"):
            t = json.load(open(f, encoding="utf-8"))
            t = t.get("markdown_texts", "") if isinstance(t, dict) else t
            for m in WEEK.finditer(t):               # whole page: 1894 puts the
                mm = month(m.group(5))               # foreign caption past 15k
                if not mm: continue
                try: wk = datetime.date(int(m.group(6)), mm, int(m.group(4))).isocalendar()[1]
                except ValueError: continue
                seg = t[max(0, m.start()-400):m.start()]
                if GERMAN.search(seg):   have[("german",  int(m.group(6)))].add(wk)
                if "Auslandes" in seg:   have[("foreign", int(m.group(6)))].add(wk)
    return have

if __name__ == "__main__":
    have = scan()
    print("kind     year  season weeks /26   missing")
    for kind in ("german", "foreign"):
        for yr in range(1889, 1896):
            s = have[(kind, yr)] & SEASON
            miss = sorted(SEASON - s)
            print(f"  {kind:7} {yr}   {len(s):3} /26        "
                  f"{','.join(map(str,miss)) if len(miss)<=10 else str(len(miss))+' wks'}")
        print()
