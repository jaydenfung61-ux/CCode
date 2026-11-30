import json, sys, importlib.util
sp = importlib.util.spec_from_file_location("text", "text.py"); text = importlib.util.module_from_spec(sp); sp.loader.exec_module(text)
model = json.load(open("model.json")); hist = json.load(open("hist.json"))
out = {"meta": {"fx": 1.43, "asof": "2026-11-27", "decks": {"base": {"au":3800,"ag":46,"cu":5.00,"brent":85},
        "bull": {"au":4400,"ag":60,"cu":5.75,"brent":100}, "bear": {"au":3300,"ag":38,"cu":4.25,"brent":70}},
        "ttm": {"au":4150,"ag":60,"cu":5.40,"brent":97}, "industry": text.INDUSTRY,
        "months": "2023-12..2026-11"}, "co": {}}
for t, m in model.items():
    tx = text.T[t]; assert len(hist[t]) == 36, t
    out["co"][t] = {**m, **tx, "sector": text.SECTOR[t], "hist": hist[t]}
assert len(out["co"]) == 30
json.dump(out, open(sys.argv[1], "w"), separators=(",", ":"))
print("ok", len(json.dumps(out)) // 1024, "KB")
