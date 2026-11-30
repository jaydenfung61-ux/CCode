import json, sys, importlib.util
sp = importlib.util.spec_from_file_location("text", "text.py"); text = importlib.util.module_from_spec(sp); sp.loader.exec_module(text)
model = json.load(open("model.json")); hist = json.load(open("hist.json")); PEAKS = json.load(open("peaks.json"))
import importlib.util as _u
_s = _u.spec_from_file_location("model_decks", "model.py")
src = open("model.py").read(); ns = {}
exec(src.split("def cad")[0], ns)   # FX, DECKS, TTM only
out = {"meta": {"fx": ns["FX"], "asof": "2026-11-27", "decks": ns["DECKS"], "ttm": ns["TTM"], "industry": text.INDUSTRY,
        "months": "2023-12..2026-11"}, "co": {}}
for t, m in model.items():
    tx = text.T[t]; assert len(hist[t]) == 36, t
    pk = max(range(36), key=lambda i: hist[t][i])
    out["co"][t] = {**m, **tx, "sector": text.SECTOR[t], "hist": hist[t], "peakIdx": pk, "peakClose": hist[t][pk]}
    out["co"][t].setdefault("sep9", None)
    out["co"][t]["peakHi"], out["co"][t]["peakWhen"] = PEAKS[t]
assert len(out["co"]) == 30
json.dump(out, open(sys.argv[1], "w"), separators=(",", ":"))
print("ok", len(json.dumps(out)) // 1024, "KB")
