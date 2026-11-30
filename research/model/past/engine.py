"""Valuation engine for earlier TSX30 classes. Same rules and decks as the 2026 model.

Each company entry is a dict. Valuation kinds:
  pe   : eps (2027E, in the quote currency), pe; bull/bear as (eps, pe)
  ev   : ebitda (2027E, m, in val_cur), mult, nd (net debt, m, val_cur), sh (m); bull/bear as (ebitda, mult)
  pb   : bv (book value per share, val_cur), pb; bull/bear as pb multiples
  fcf  : fcf (2027E, m, val_cur), yld, nd, sh; bull/bear as (fcf, yld)
  prod : producer (gold): prod (Moz), aisc, tf, yld, nc (net cash US$m), sh, eps_ttm (quote cur), pe
  blend: list of two other valuation dicts, averaged
  deal : pending cash takeover: px (deal price), bear (standalone value)
  nr   : not rated (reason in notes)
  acq  : acquired (no rating)
  failed: delisted after insolvency (no rating)
All values convert to the quote currency (cur) for comparison with the price.
"""
import json
FX = 1.43
DECKS = {"base": dict(au=3800, ag=46, cu=6.00, brent=85), "bull": dict(au=4400, ag=60, cu=6.75, brent=100),
         "bear": dict(au=3300, ag=38, cu=5.25, brent=70)}
TTM_AU = 4150

def conv(x, frm, to):
    if frm == to: return x
    return x * FX if (frm, to) == ("USD", "CAD") else x / FX

def f(x, d=2): return f"{x:,.{d}f}"

def rating(up):
    return "Buy" if up > 0.15 else ("Sell" if up < -0.15 else "Hold")

def value(v, cur):
    k = v["kind"]; vc = v.get("val_cur", cur); sym = "US$" if vc == "USD" else "C$"; qs = "US$" if cur == "USD" else "C$"
    out, lines = {}, []
    if k == "pe":
        out["base"] = v["eps"] * v["pe"]; out["bull"] = v["bull"][0] * v["bull"][1]; out["bear"] = v["bear"][0] * v["bear"][1]
        out = {s: conv(x, vc, cur) for s, x in out.items()}
        lines.append(f"2027E EPS {sym}{f(v['eps'])} x target P/E {v['pe']}x = {qs}{f(out['base'])}.")
        lines.append(f"Bull: {sym}{f(v['bull'][0])} at {v['bull'][1]}x. Bear: {sym}{f(v['bear'][0])} at {v['bear'][1]}x.")
    elif k == "ev":
        g = lambda e, m: conv((e * m - v["nd"]) / v["sh"], vc, cur)
        out = {"base": g(v["ebitda"], v["mult"]), "bull": g(*v["bull"]), "bear": g(*v["bear"])}
        lines.append(f"2027E EBITDA {sym}{f(v['ebitda'],0)}M x target EV/EBITDA {v['mult']}x, less net debt {sym}{f(v['nd'],0)}M, over {f(v['sh'],1)}M shares = {qs}{f(out['base'])}.")
        lines.append(f"Bull: {sym}{f(v['bull'][0],0)}M at {v['bull'][1]}x. Bear: {sym}{f(v['bear'][0],0)}M at {v['bear'][1]}x.")
    elif k == "fcf":
        g = lambda c, y: conv((c / y - v["nd"]) / v["sh"], vc, cur)
        out = {"base": g(v["fcf"], v["yld"]), "bull": g(*v["bull"]), "bear": g(*v["bear"])}
        lines.append(f"2027E free cash flow {sym}{f(v['fcf'],0)}M at a {v['yld']*100:.1f}% target yield, less net debt {sym}{f(v['nd'],0)}M, over {f(v['sh'],1)}M shares = {qs}{f(out['base'])}.")
        lines.append(f"Bull: {sym}{f(v['bull'][0],0)}M at {v['bull'][1]*100:.1f}%. Bear: {sym}{f(v['bear'][0],0)}M at {v['bear'][1]*100:.1f}%.")
    elif k == "pb":
        g = lambda m: conv(v["bv"] * m, vc, cur)
        out = {"base": g(v["pb"]), "bull": g(v["bull"]), "bear": g(v["bear"])}
        lines.append(f"Book value {sym}{f(v['bv'])} per share x target {v['pb']}x = {qs}{f(out['base'])}.")
        lines.append(f"Bull {v['bull']}x, bear {v['bear']}x.")
    elif k == "prod":
        for s, d in DECKS.items():
            fcf = v["prod"] * 1e6 * (d["au"] - v["aisc"]) * v["tf"]
            fv = conv((fcf / v["yld"] + v["nc"] * 1e6) / (v["sh"] * 1e6), "USD", cur)
            de = conv(v["prod"] * 1e6 * (d["au"] - TTM_AU) * v["tf"] / (v["sh"] * 1e6), "USD", cur)
            pv = (v["eps_ttm"] + de) * v["pe"]
            out[s] = (fv + pv) / 2
            if s == "base": b = (fcf, fv, v["eps_ttm"] + de, pv)
        lines.append(f"Gold deck US$3,800 base, US$4,400 bull, US$3,300 bear.")
        lines.append(f"Sustaining FCF 2027E = {f(v['prod'],3)}Moz x (gold - AISC US${f(v['aisc'],0)}) x {v['tf']:.2f} after tax = US${f(b[0]/1e6,0)}M; at a {v['yld']*100:.1f}% yield plus net cash US${f(v['nc'],0)}M over {f(v['sh'],1)}M shares = {qs}{f(b[1])}.")
        lines.append(f"Earnings value: trailing EPS {qs}{f(v['eps_ttm'])} adjusted to the deck = {qs}{f(b[2])} x {v['pe']}x = {qs}{f(b[3])}. Target = average = {qs}{f(out['base'])}.")
    elif k == "deal":
        out = {"base": v["px"], "bull": v["px"], "bear": v["bear"]}
        lines.append(f"Agreed takeover price {qs}{f(v['px'])} per share in cash. Bull case equals the deal price; bear case is a standalone value of {qs}{f(v['bear'])} if the deal fails.")
    elif k == "blend":
        parts = [value(p, cur) for p in v["parts"]]
        out = {s: sum(p[0][s] for p in parts) / len(parts) for s in ("base", "bull", "bear")}
        for p in parts: lines += p[1]
        lines.append(f"Target = average of the methods = {qs}{f(out['base'])}.")
    return {s: max(x, 0) for s, x in out.items()}, lines

def build(entries):
    res = {}
    for e in entries:
        q = e.get("q", {}); v = e["val"]; cur = q.get("cur", "CAD")
        r = dict(e); r.pop("val")
        if v["kind"] in ("nr", "acq", "failed"):
            lab = {"acq": "Acquired", "nr": "Not rated", "failed": "Delisted"}[v["kind"]]
            r.update(tgt=None, bull=None, bear=None, up=None, rating=lab, method=v.get("notes", []), primary=lab)
        else:
            o, lines = value(v, cur)
            up = o["base"] / q["p"] - 1
            r.update(tgt=round(o["base"], 2), bull=round(o["bull"], 2), bear=round(o["bear"], 2), up=round(up, 4),
                     rating=rating(up), method=v.get("pre", []) + lines + v.get("notes", []), primary=v.get("primary", v["kind"]))
        r.setdefault("conf", "Standard")
        res[e["t"]] = r
    return res
