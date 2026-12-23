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
t = open(os.path.join(H, "template.html"), encoding="utf-8").read()
t = t.replace("@@DATA@@", open(sys.argv[1]).read()).replace("@@AGES@@", json.dumps(A)).replace("@@IMG@@", base64.b64encode(open(sys.argv[2], "rb").read()).decode())
open(os.path.join(H, "index.html"), "w", encoding="utf-8", newline="\n").write(t); print(len(t))
