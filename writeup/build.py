"""Fill template.html with the London series, London rates by age, and a scan crop.
Usage: build.py london_weekly.json hamburg_1890.jpg"""
import base64, json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(H); sys.path.insert(0, R)
import denominators as N
J = json.load(open(os.path.join(R, "excess_london_all.json")))
names = [("age_0_1", "Under 1", 1), ("age_1_5", "1 to 5", 0), ("age_5_20", "5 to 20", 0), ("age_20_40", "20 to 40", 0), ("age_40_60", "40 to 60", 0), ("age_60_plus", "Over 60", 1)]
yr = dict(zip([k for k in J["age_all"] if k[0] == "W"], (1890, 1891, 1892, 1894, 1895)))
A = [dict(n=n, hot=h, v=[[round(x / N.hanlon_bands(y)[c] * 1e4, 1) for x in (J[c][w]["excess"], *J[c][w]["ci"])] for w, y in yr.items()]) for c, n, h in names]
for a in A: print(a)
# appendix: every place and wave from the pre-registered run, and infants against everyone older in the foreign cities
def span(a, b):
    M = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(); y, m = a[:4], M[int(a[5:7]) - 1]; z, n = b[:4], M[int(b[5:7]) - 1]
    return f"{m} {y}" if (y, m) == (z, n) else f"{m}–{n} {z}" if y == z else f"{m} {y[2:]}–{n} {z[2:]}"
F = json.load(open(os.path.join(R, "data", "results_rule.json")))
X = json.load(open(os.path.join(R, "data", "results_added_rule.json")))["Dresden"]  # its intervals are already rates
PL = [("Berlin", "Berlin", ""), ("Muenchen", "Munich", ""), ("Denmark", "Denmark", ""), ("Hamburg", "Hamburg", "No first wave under our rule, so it couldn't be tested."),
      ("Breslau", "Breslau (now Wrocław)", "No first wave under our rule, so it couldn't be tested."),
      ("Dresden", "Dresden", "Added after the first round, using its own census ages from an 1893 yearbook."),
      ("Nuernberg", "Nuremberg", "Not counted: the journal printed no table of its 1890 deaths, which covers most of the first wave.")]
AG = [("0_1", "Under 1"), ("1_5", "1 to 5"), ("5_20", "5 to 20"), ("20_40", "20 to 40"), ("40_60", "40 to 60"), ("60p", "Over 60")]
AP = []
for k, n, note in PL:
    o = X if k == "Dresden" else F[k]; ages = AG if k == "Denmark" else [a for a in AG if a[0] not in ("1_5", "5_20")]
    AP.append(dict(n=n, note=note, w=[span(*w) for w in o["waves"]],
                   a=[[l, [[round(e["rate"], 1)] + [round(c if k == "Dresden" else c * e["rate"] / e["excess"], 1) for c in e["ci"]] for e in o["excess"][b]]] for b, l in ages]))
NO = json.load(open(os.path.join(R, "data", "results_norway_country_rule.json")))
AP.insert(3, dict(n="Norway", note="Added after the first round. Norway's tables use their own age groups, and babies are inside the youngest one.", w=[span(*w) for w in NO["waves"]],
                  a=[[l, [[round(v, 2) for v in (e["rate"], *e["ci"])] for e in NO["excess"][b]]] for b, l in (("0_4", "Under 5"), ("5_14", "5 to 14"), ("15_29", "15 to 29"), ("30_59", "30 to 59"), ("60p", "Over 60"))]))
def more(f, n, note, ages):
    o = json.load(open(os.path.join(R, "data", f)))
    return dict(n=n, note=note, w=[span(*w[:2]) for w in o["waves"]], a=[[l, [[round(v, 2) for v in (e["rate"], *e["ci"])] for e in o["excess"][b]]] for b, l in ages])
AP.insert(4, more("results_newyork_rule.json", "New York City", "Added after the first round. The autumn 1891, spring 1892 and spring 1895 waves show little or no clear excess over 65, so they may not be influenza. No data for 1893.",
                  [("0_1", "Under 1"), ("1_5", "1 to 5"), ("5_64", "5 to 64"), ("65p", "65 and over")]))
AP.append(more("results_victoria_fixed.json", "Victoria, Australia", "Not counted: our rule finds no first wave, so these are the calendar dates we fixed in advance. The first one follows an unusually deadly summer.", AG))
EN = {"Rom": "Rome", "Wien": "Vienna", "Warschau": "Warsaw", "Krakau": "Kraków", "Lemberg": "Lviv", "Brünn": "Brno", "Christiania": "Oslo"}
FC = [[EN.get(o["city"], o["city"]), [[o["start"][:7], round(o["infants_pct"]), round(o["rest_pct"])]] + [[s[:7], round(a), round(b)] for s, a, b in o["later"]]]
      for o in json.load(open(os.path.join(R, "data", "exploratory_infants_vs_rest.json"), encoding="utf-8")) if o["city"] != "London"]
FC.sort(key=lambda c: c[0])
DE = {"Köln": "Cologne", "Hannover": "Hanover", "Danzig": "Gdańsk", "Stettin": "Szczecin", "Posen": "Poznań", "Königsberg i.Pr.": "Kaliningrad", "Straßburg i.E.": "Strasbourg", "Mülhausen i.E.": "Mulhouse",
      "M.Gladbach": "Mönchengladbach", "Frankfurt a.M.": "Frankfurt (Main)", "Frankfurt a.O.": "Frankfurt (Oder)", "Freiburg i.B.": "Freiburg", "Halle a.S.": "Halle", "Plauen i.V.": "Plauen"}
GC = sorted([DE.get(o["city"], o["city"]), [[w["start"][:7], round(w["infants"]), round(w["older"])] for w in o["est"]]]
            for o in json.load(open(os.path.join(R, "data", "results_gap_rule.json"), encoding="utf-8")) if "L1" in o)
print("German cities", len(GC), "older rose more", sum(w[0][2] > w[0][1] for _, w in GC))
v = [x for c in FC for w in c[1] for x in w[1:]]; print("foreign range", min(v), max(v)); print([(p["n"], p["w"]) for p in AP])
t = open(os.path.join(H, "template.html"), encoding="utf-8").read()
t = t.replace("@@GER@@", json.dumps(GC, ensure_ascii=False)).replace("@@APX@@", json.dumps(AP, ensure_ascii=False)).replace("@@FOR@@", json.dumps(FC, ensure_ascii=False)).replace("@@DATA@@", open(sys.argv[1]).read()).replace("@@AGES@@", json.dumps(A)).replace("@@IMG@@", base64.b64encode(open(sys.argv[2], "rb").read()).decode())
open(os.path.join(H, "index.html"), "w", encoding="utf-8", newline="\n").write(t); print(len(t))
