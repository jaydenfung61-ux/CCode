import json, os, sys, importlib.util
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import engine, lists

def load(mod):
    sp = importlib.util.spec_from_file_location(mod, os.path.join(D, mod + ".py")); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m

out = {"classes": {}, "co": {}, "release": lists.RELEASE, "hypo": lists.HYPO}
done_years = []
for y in sorted(lists.L, reverse=True):
    if not os.path.exists(os.path.join(D, f"c{y}.py")): continue
    done_years.append(y)
    mod = load(f"c{y}")
    H = json.load(open(os.path.join(D, f"h{y}.json"))) if os.path.exists(os.path.join(D, f"h{y}.json")) else {}
    Rr = json.load(open(os.path.join(D, f"r{y}.json"))) if os.path.exists(os.path.join(D, f"r{y}.json")) else {}
    res = engine.build(mod.C)
    for t, r in res.items():
        h = H.get(t, {})
        r["hist"] = {"start": h.get("start"), "c": h.get("c", [])}
        rel = Rr.get(t); pk = h.get("peak")
        if rel and y in lists.HYPO:
            r["rel"] = {"year": y, "price": rel[0], "peak": None, "peakWhen": None}
        elif rel:
            peak = pk[0] if pk else rel[1]; when = pk[1] if pk else "release day"
            if rel[1] > peak: peak, when = rel[1], f"{lists.RELEASE[y]} (release day)"
            r["rel"] = {"year": y, "price": rel[0], "peak": peak, "peakWhen": when}
        else:
            r["rel"] = {"year": y, "price": None, "peak": pk[0] if pk else None, "peakWhen": pk[1] if pk else None}
        r["histNote"] = h.get("note") or ("Monthly price chart not loaded for hypothetical classes." if y in lists.HYPO else None)
        out["co"][t] = r

for y in sorted(lists.L, reverse=True):
    if y in lists.HYPO: continue
    rows = []
    for rank, name, t, gain in lists.L[y]:
        status = "2026" if t in lists.COVERED_2026 else ("report" if t in out["co"] else "pending")
        rows.append({"rank": rank, "name": name, "t": t, "gain": gain, "status": status})
    out["classes"][y] = rows
# every class each company appeared in
for y, rows in out["classes"].items():
    for r in rows:
        if r["t"] in out["co"]:
            out["co"][r["t"]].setdefault("appear", []).append([int(y), r["rank"], r["gain"]])
out["pre"] = json.load(open(os.path.join(D, "hypo_lists.json")))
json.dump(out, open(sys.argv[1], "w"), separators=(",", ":"))
print("years with reports:", done_years, "companies:", len(out["co"]), "size KB:", os.path.getsize(sys.argv[1]) // 1024)
for t, r in out["co"].items():
    print(f"{t:6} {r['q'].get('p','-'):>9} tgt {str(r['tgt']):>9} up {'' if r['up'] is None else round(r['up']*100,1)}% {r['rating']:9} rel {r['rel']['price']} peak {r['rel']['peak']} {r['rel']['peakWhen']}")
