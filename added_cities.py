"""Deviation D9: H1-H4 for Elberfeld and Dresden with their own 1890 census ages. Usage: python added_cities.py [--windows fixed] [--boot N]"""
import argparse, json, os
import numpy as np, pandas as pd
import confirmatory as C
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--windows", default="rule"); ap.add_argument("--boot", type=int, default=1000); a = ap.parse_args()
    s = pd.read_csv(os.path.join(C.HERE, "data", "city_age_1890_added.csv"), comment="#").set_index("city"); out = {}; read = pd.read_csv
    for city in s.index:
        # city_frame looks the city up in city_age_1890.csv; give it a table that holds this city's own row
        own = s.loc[[city]].rename(index={"Dresden": "dresden_leipzig_chemnitz"}).reset_index()
        C.pd.read_csv = lambda p, *x, **k: own.copy() if str(p).endswith("city_age_1890.csv") else read(p, *x, **k)
        x = C.city_frame(city); C.pd.read_csv = read
        W = C.detect(x, True)[0] if a.windows == "rule" else C.fixed(x, True); f = lambda t: t.strftime("%Y-%m")
        print(f"\n=== {city} {len(x)} months; waves:", ", ".join(f"{f(x.date[p])}..{f(x.date[q])}" for p, q, _ in W))
        pan, res, nb = C.analyse(city, x, True, W, a.boot, np.random.default_rng(18891894)); print("baseline months", nb)
        o = dict(waves=[[f(x.date[p]), f(x.date[q])] for p, q, _ in pan], excess={c: [dict(obs=float(r["obs"]), exp=float(r["exp"]), excess=float(r["ex"]), rate=float(1e4 * r["ex"] / r["pop"]), ci=[float(v) for v in np.percentile(1e4 * r["sim"] / r["pop"], [2.5, 97.5])]) for r in res[c]] for c in C.ALL})
        for c in ("0_1", "20_40", "40_60", "60p", "all"): print(f"  {c:6}", "  ".join(f"{r['rate']:+7.1f} ({r['ci'][0]:+.0f} to {r['ci'][1]:+.0f})" for r in o["excess"][c]))
        if len(pan) >= 2 and pan[0][2] < pd.Timestamp("1890-09-01"):
            o["tests"] = json.loads(json.dumps(C.verdicts(res), default=float))
            for h, v in o["tests"].items(): print("  ", h, {k: round(z, 2) if isinstance(z, float) else [round(t, 2) for t in z] if isinstance(z, list) else z for k, z in v.items()})
        else: print("   non-analysable: needs a first wave and a later one")
        out[city] = o
    json.dump(out, open(os.path.join(C.HERE, "data", f"results_added_{a.windows}.json"), "w"), indent=1)
