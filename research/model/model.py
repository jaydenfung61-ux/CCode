"""TSX30 2026 valuation model.

Every price target is computed here from stated inputs. Company figures come from
Q3 2026 releases and filings found in this session; anything assumed is labelled.
Output: reports_model.json (targets, scenarios, method text, forecast rows).
"""
import json, sys

FX = 1.43            # CAD per USD, from CLS NYSE US$203.24 vs TSX C$290.26 (Nov 27, 2026)
DECKS = {
    "base": dict(au=3800, ag=46, cu=6.00, brent=85),
    "bull": dict(au=4400, ag=60, cu=6.75, brent=100),
    "bear": dict(au=3300, ag=38, cu=5.25, brent=70),
    "sep9": dict(au=4409, ag=66, cu=6.66, brent=97.8),   # spot on Sep 9, 2026 (TSX30 release)
}
TTM = dict(au=4150, ag=60, cu=6.10, brent=97)   # assumed trailing realized prices
LB_PER_T = 2204.62

def cad(usd): return usd * FX

def rating(up):
    if up > 0.15: return "Buy"
    if up < -0.15: return "Sell"
    return "Hold"

R = {}
SEP9 = {}

def put(t, price, base, bull, bear, method, fc, conf="Standard", spec=False, primary="", sep9=None):
    sep9 = base if sep9 is None else max(sep9, 0)
    base, bull, bear = max(base, 0), max(bull, 0), max(bear, 0)
    up = base / price - 1
    R[t] = dict(price=price, tgt=round(base, 2), bull=round(bull, 2), bear=round(bear, 2), sep9=round(sep9, 2),
                up=round(up, 4), rating=rating(up), conf=conf, spec=spec,
                method=method, fc=fc, primary=primary)

def f(x, d=2): return f"{x:,.{d}f}"

# ---------- Gold and silver producers: blend of (a) P/E on 2027E EPS and (b) sustaining FCF yield ----------
def producer(t, price, sh_m, prod_moz, aisc, tf, yld, net_cash_usd_m, eps_ttm_cad=None, pe=None,
             extra_note="", corp_usd_m=0, conf="Standard", kind="gold", fc=None, adj_label=""):
    out = {}
    for k, d in DECKS.items():
        px = d["au"] if kind == "gold" else d["ag"]
        ttm_px = TTM["au"] if kind == "gold" else TTM["ag"]
        fcf = prod_moz * 1e6 * (px - aisc) * tf - corp_usd_m * 1e6
        fcf_val = (fcf / yld + net_cash_usd_m * 1e6) * FX / (sh_m * 1e6)
        if eps_ttm_cad is not None:
            d_eps = prod_moz * 1e6 * (px - ttm_px) * tf / (sh_m * 1e6) * FX
            eps27 = eps_ttm_cad + d_eps
            pe_val = eps27 * pe
            out[k] = (fcf_val + pe_val) / 2, fcf, fcf_val, eps27, pe_val, d_eps
        else:
            out[k] = fcf_val, fcf, fcf_val, None, None, None
    b = out["base"]
    unit = "oz" if kind == "gold" else "oz Ag"
    pxl = "gold" if kind == "gold" else "silver"
    m = [f"Price deck: {pxl} US${f(DECKS['base']['au'] if kind=='gold' else DECKS['base']['ag'],0)}/oz base, "
         f"US${f(DECKS['bull']['au'] if kind=='gold' else DECKS['bull']['ag'],0)} bull, US${f(DECKS['bear']['au'] if kind=='gold' else DECKS['bear']['ag'],0)} bear.",
         f"Sustaining free cash flow 2027E = {f(prod_moz,3)}M {unit} x (price - AISC US${f(aisc,0)}) x {tf:.2f} after tax"
         + (f" - US${f(corp_usd_m,0)}M corporate" if corp_usd_m else "") + f" = US${f(b[1]/1e6,0)}M.",
         f"Cash flow value = FCF / {yld*100:.1f}% target yield + net cash US${f(net_cash_usd_m,0)}M, over {f(sh_m,1)}M shares at {FX} CAD/USD = C${f(b[2])}."]
    if b[3] is not None:
        m.append(f"Earnings value: trailing EPS C${f(eps_ttm_cad)}{adj_label} adjusted for the lower metal price ({'+' if b[5]>=0 else ''}{f(b[5])}) = 2027E EPS C${f(b[3])}, x {pe}x = C${f(b[4])}.")
        m.append(f"Price target = average of the two methods = C${f(b[0])}.")
    else:
        m.append("Trailing earnings are distorted, so the target uses the cash flow method only.")
    if extra_note: m.append(extra_note)
    if fc is None: fc = []
    put(t, price, out["base"][0], out["bull"][0], out["bear"][0], m, fc, conf=conf, sep9=out["sep9"][0],
        primary="Blend: P/E and FCF yield" if b[3] is not None else "FCF yield")
    return b

# ---------- Developers: risked NAV from the company's own study, re-priced to the deck ----------
def developer(t, price, sh_m, nav_fn, risk, cash_usd_m, debt_usd_m, notes, fc, conf="Standard", cur="USD"):
    vals = {}
    for k, d in DECKS.items():
        nav = nav_fn(d)
        eq = nav * risk + cash_usd_m - debt_usd_m
        v = (eq * (FX if cur == "USD" else 1.0)) / sh_m
        vals[k] = (v, nav, eq)
    b = vals["base"]
    sym = "US$" if cur == "USD" else "C$"
    m = notes + [f"Re-priced NAV (base deck) = {sym}{f(b[1],0)}M; x {risk:.2f} risk factor"
                 + (f" + cash {sym}{f(cash_usd_m,0)}M" if cash_usd_m else "")
                 + (f" - debt {sym}{f(debt_usd_m,0)}M" if debt_usd_m else "")
                 + f" = {sym}{f(b[2],0)}M equity, over {f(sh_m,1)}M shares = C${f(b[0])}."]
    put(t, price, vals["base"][0], vals["bull"][0], vals["bear"][0], m, fc, conf=conf, spec=True, sep9=vals["sep9"][0],
        primary="Risked NAV")

# ======================= COMPANIES =======================

# 1 CLS - Celestica (USD reporting)
eps26, eps27g = 11.55, 21.50
est27 = eps27g * 0.90
base = cad(est27 * 14); bull = cad(eps27g * 16); bear = cad(15.0 * 10)
put("CLS", 290.26, base, bull, bear,
    ["Company 2027 guidance: revenue US$40.0B, adjusted operating margin 9.0%, adjusted EPS US$21.50.",
     f"My 2027E adjusted EPS = guidance less a 10% execution haircut = US${f(est27)}.",
     f"Target P/E 14x (discount to large-cap AI hardware peers for customer concentration) = US${f(est27*14)} = C${f(base)}.",
     "Bull: guidance met at 16x. Bear: EPS US$15.00 (AI capex pause) at 10x."],
    [["Revenue", "US$21.0B (guided)", "US$36.0B", "Guide US$40.0B; my estimate allows for slippage"],
     ["Adjusted operating margin", "~8.5%", "8.8%", "Q3 2026 was 8.5%; 2027 guide 9.0%"],
     ["Adjusted EPS", "US$11.55 (guided)", f"US${f(est27)}", "Guide US$21.50"],
     ["Free cash flow", "~US$460M (guided)", "Negative to low", "2027 capex plan US$1.5B to US$2.0B"]],
    primary="P/E on 2027E")

# 2 MAU - Montage Gold (developer, first gold Q4 2026)
developer("MAU", 14.73, 407.6,
          lambda d: 3100 + (d["au"] - 3000) / 1000 * 1749, 0.85, 0, 0,
          ["Study basis: after-tax NPV5 US$3.1B at US$3,000 gold (March 2026 presentation) and US$1.089B at US$1,850 (2024 study), so roughly US$1.75B of NPV per US$1,000/oz.",
           "Risk factor 0.85: construction on budget and ahead of schedule, first gold targeted Q4 2026, before a full year of steady operation.",
           "Cash at September 30 was not found, so none is added; exploration upside around Koné is not valued."],
          [["Gold production", "First pour Q4 2026", "~250koz (ramp-up)", "Study: 300koz+/yr in first 8 years"],
           ["AISC", "n/a", "~US$900-1,000/oz", "Study: US$899 first 3 years, US$998 life of mine"],
           ["Construction capital", "US$686M committed (Jun 30)", "Complete", "Total estimates range US$712M-860M"]])

# 3 TNZ - Tenaz Energy (CAD, EV/FFO)
ffo26 = 131.3 * 4
def tnz(ffo, mult): return (ffo * mult - 366.1) / 33.062
base, bull, bear = tnz(ffo26 * 0.75, 4.0), tnz(470, 5.0), tnz(315, 3.0)
put("TNZ", 44.47, base, bull, bear,
    [f"Q3 2026 funds flow C$131.3M (C$3.97/share); annualized C${f(ffo26,0)}M at elevated European gas prices and after C$54.4M of hedging losses.",
     f"2027E funds flow assumed 25% lower as Dutch gas prices normalize: C${f(ffo26*0.75,0)}M (my assumption; I did not retrieve the 2027 guidance figures).",
     f"Target EV / funds flow 4.0x = C${f(ffo26*0.75*4,0)}M EV, less net debt C$366.1M, over 33.1M shares = C${f(base)}.",
     "Bull: C$470M at 5.0x. Bear: C$315M at 3.0x."],
    [["Production", "22,122 boe/d (Q3)", "~22,000 boe/d", "Record quarter, despite ~1,100 boe/d downtime"],
     ["Funds flow", "C$131.3M (Q3)", f"C${f(ffo26*0.75,0)}M", "Assumes gas price normalization"],
     ["Net debt", "C$366.1M", "Lower", "Includes NAM contingent consideration"]],
    primary="EV / funds flow")

# 4 VNP - 5N Plus (USD)
def vnp(ebitda, mult): return cad(ebitda * mult - 32.4) / 89.94
base, bull, bear = vnp(105 * 1.15, 14), vnp(105 * 1.25, 18), vnp(105, 10)
put("VNP", 33.74, base, bull, bear,
    ["2026 guidance: adjusted EBITDA at the high end of US$100M-105M; revenue up 25-30%.",
     f"2027E adjusted EBITDA = US$105M x 1.15 = US${f(105*1.15,0)}M (growth from space solar and capacity expansion, offset by lower gross margin).",
     f"Target EV/EBITDA 14x, less net debt US$32.4M, over 89.9M shares = C${f(base)}.",
     "The market price implies about 20x 2026 EBITDA. Bull: +25% growth at 18x. Bear: flat EBITDA at 10x."],
    [["Revenue", "+25-30% vs 2025 (guided)", "+12%", "Q3 revenue US$136.4M, +30%"],
     ["Adjusted EBITDA", "US$100-105M (high end)", f"US${f(105*1.15,0)}M", "Q3 US$31.1M, +7%"],
     ["Adjusted gross margin", "31.4% (Q3)", "~31%", "Down from 36.9% a year earlier"],
     ["Net debt / EBITDA", "0.31x", "<0.3x", "Net debt US$32.4M"]],
    primary="EV/EBITDA")

# 5 ASM - Avino (silver producer, AISC assumed)
producer("ASM", 5.84, 169.37, 2.30, 24.0, 0.70, 0.10, 0, eps_ttm_cad=0.361, pe=10, kind="silver",
         extra_note="AISC of US$24/oz AgEq is my assumption: the Q3 figure was not in the results I found. Treat this target as low confidence.",
         conf="Low",
         fc=[["Silver-equivalent production", "2.2-2.5Moz AgEq (guided, low end)", "~2.4Moz AgEq", "Q3: 582,836 oz AgEq"],
             ["La Preciosa", "105,867 oz AgEq (Q3)", "Ramping", "Up 5% from Q2"],
             ["EPS", "C$0.36 trailing", "~C$0.17", "Lower silver price"]])

# 6 DSV - Discovery (Porcupine)
producer("DSV", 9.88, 814.12, 0.300, 2100, 0.70, 0.075, 450.7,
         extra_note="Kidd Operations (bought June 1, 2026) is excluded because its margin is not disclosed, so the target is conservative. Net cash assumes no drawn debt; cash was US$450.7M.",
         fc=[["Gold production", "260-300koz (guided)", "~300koz", "Q3 record 70,564 oz; YTD 198,142 oz"],
             ["AISC", "US$1,950-2,250/oz (guided)", "~US$2,100/oz", "Q3 US$2,293/oz"],
             ["Free cash flow", "US$86.9M (Q3)", "~US$357M", "At US$3,800 gold"]])

# 7 ABRA - AbraSilver (developer)
def abra_nav(d):
    rev_chg = 0.55 * (d["ag"] / 50 - 1) + 0.45 * (d["au"] / 3650 - 1)
    return 3000 * (1 + 2.5 * rev_chg)
developer("ABRA", 10.10, 160.96, abra_nav, 0.45, 66.4, 0,
          ["Study basis: June 2026 definitive feasibility study, after-tax NPV5 US$3.0B at US$50 silver and US$3,650 gold; initial capex US$722M.",
           "Re-pricing: revenue is about 55% silver and 45% gold; I assume NPV moves 2.5x the revenue change.",
           "Risk factor 0.45: final investment decision targeted Q2 2027, construction financing not yet arranged, Argentina.",
           "Cash: C$95M raised in 2026 offerings (about US$66M); actual cash balance not found."],
          [["Development stage", "Feasibility done; Worley engineering", "Investment decision Q2 2027", ""],
           ["Initial capex", "US$722M", "Financing needed", "Includes US$98M contingency"],
           ["Life-of-mine AISC", "~US$20/oz AgEq", "", "25-year mine life at 9,000 t/d"]])

# 8 GMIN - G Mining Ventures (producer + Oko West NAV)
vals = {}
for k, d in DECKS.items():
    tz = 0.175e6 * (d["au"] - 1591) * 0.70 / 0.075
    oko = (2200 + (d["au"] - 2500) / 1000 * 2000) * 1e6 * 0.90
    vals[k] = cad(tz + oko + 137e6) / 296.18e6, tz, oko
b = vals["base"]
SEP9["GMIN"] = vals["sep9"][0]
put("GMIN", 46.88, b[0], vals["bull"][0], vals["bear"][0],
    ["Sum of parts. Tocantinzinho: 175koz x (gold - AISC US$1,591) x 0.70, valued at a 7.5% FCF yield = US$" + f(b[1]/1e6,0) + "M.",
     "Oko West: study after-tax NPV5 US$2.2B at US$2,500 and US$3.2B at US$3,000 (April 2025), so about US$2.0B per US$1,000/oz; re-priced to US$3,800 and risked at 0.90 (on schedule, first gold H2 2027) = US$" + f(b[2]/1e6,0) + "M.",
     f"Plus cash US$137M, over 296.2M shares = C${f(b[0])}.",
     "The market price implies more value than the studies support, likely for resource growth at Oko West."],
    [["Gold production", "160-190koz (guided, midpoint)", "~175koz + Oko start", "Q3 44,960 oz, +22% q/q"],
     ["AISC", "US$1,591/oz (Q3)", "~US$1,600/oz", "Cash cost US$960/oz"],
     ["Free cash flow", "US$80M (Q3)", "Negative", "Oko West build: US$133M spent in Q3"]],
    primary="Sum of parts")

# 9 BDT - Bird Construction (CAD)
def bdt(ebitda, mult): return (ebitda * mult - 220) / 55.40
base, bull, bear = bdt(400, 10), bdt(425, 11), bdt(350, 8)
put("BDT", 75.24, base, bull, bear,
    ["2027 guidance: revenue C$4.9B-5.1B, targeting an 8% adjusted EBITDA margin, so about C$400M of EBITDA.",
     "Net debt estimated at C$220M from adjusted net debt of 0.76x trailing EBITDA (about C$290M).",
     f"Target EV/EBITDA 10x = C$4.0B, less net debt, over 55.4M shares = C${f(base)}.",
     "Bull: 8.5% margin at 11x. Bear: 7% margin at 8x."],
    [["Construction revenue", "~C$4.3B (growth near 25%)", "C$5.0B", "Q3 C$1,300.9M, +36.7%"],
     ["Adjusted EBITDA margin", "6.9% (9 months)", "8.0%", "Q3 8.2%"],
     ["Backlog", "C$6.4B + C$6.6B pending", "Rising", "About C$13B combined"]],
    primary="EV/EBITDA")

# 10 FDY - Faraday Copper (explorer)
developer("FDY", 3.25, 294.32,
          lambda d: 713 * (1 + 3.0 * (d["cu"] / 3.80 - 1)), 0.25, 0, 0,
          ["Study basis: May 2023 preliminary economic assessment, after-tax NPV7 US$713M, 15.6% IRR, initial capex US$798M. I assume it used about US$3.80/lb copper.",
           "Re-pricing: a low-IRR project is very sensitive to price, so NPV is assumed to move 3x the copper price change.",
           "Risk factor 0.25: a 2023 PEA including inferred resources, many years before a construction decision. Cash not found."],
          [["Stage", "Exploration and studies", "Updated study pending", "Q1 2026 net loss about C$9.9M"],
           ["Initial capex", "US$798M (2023 PEA)", "", "Likely higher today"],
           ["Life-of-mine AISC", "US$1.85/lb", "", "2023 PEA"]], conf="Low")

# 11 APM - Andean Precious Metals
vals = {}
for k, d in DECKS.items():
    fcf = 80e6 + (5.0e6 * (d["ag"] - 46) * 0.5 + 38e3 * (d["au"] - 3800)) * 0.70
    fcf_v = cad(fcf / 0.12 + 22e6) / 148.14e6
    d_eps = cad((5.0e6 * (d["ag"] - TTM["ag"]) * 0.5 + 38e3 * (d["au"] - TTM["au"])) * 0.70) / 148.14e6
    pe_v = (1.02 + d_eps) * 8
    vals[k] = (fcf_v + pe_v) / 2, fcf, fcf_v, 1.02 + d_eps, pe_v
b = vals["base"]
SEP9["APM"] = vals["sep9"][0]
put("APM", 4.85, b[0], vals["bull"][0], vals["bear"][0],
    ["San Bartolomé buys ore at prices linked to silver, so only half of any silver price move reaches margin (my assumption).",
     f"2027E free cash flow assumed US$80M at the base deck (Q3 2026 alone was US$69.8M at much higher silver); valued at a 12% yield for Bolivia risk, plus net cash about US$22M = C${f(b[2])}.",
     f"Earnings value: 2027E EPS C${f(b[3])} x 8x = C${f(b[4])}.",
     f"Price target = average = C${f(b[0])}."],
    [["Production", "101-109k GEO (guided)", "~105k GEO", "Q3 27,262 GEO, +6%"],
     ["Revenue", "US$196.6M (Q3)", "~US$600M", "Q3 net income US$32.3M"],
     ["Golden Queen AISC", "US$2,216/oz (Q3)", "~US$2,100/oz", "Up from US$1,682 on diesel and mining costs"]],
    primary="Blend: P/E and FCF yield")

# 12 HUT - Hut 8 (lease NPV less debt)
def hut(margin, mult, disc, years):
    ebitda = 26.6e9 / 15 * margin
    eq = (ebitda * mult - 7.7e9) / (1 + disc) ** years
    return cad(eq) / 120.04e6
base, bull, bear = hut(0.75, 11, 0.12, 2), hut(0.80, 13, 0.10, 2), hut(0.70, 9, 0.15, 2)
put("HUT", 74.15, base, bull, bear,
    ["Q3 2026 filings: about 949 MW of AI leases with about US$26.6B of contract value, and about US$7.7B of debt.",
     "My assumption: contract value spread over 15 years = US$1.77B of revenue a year once in service, at a 75% EBITDA margin = US$1.33B.",
     f"Value at 11x EBITDA, less US$7.7B of debt, discounted 2 years at 12% to reflect build and lease start-up = C${f(base)}.",
     "Bitcoin mining is not separately valued. Every input here is an assumption, so confidence is low."],
    [["Revenue", "US$71.1M (Q3)", "Rising as leases start", "Down from US$83.5M after asset sales"],
     ["Adjusted EBITDA", "US$33.0M (Q3)", "n/m", "New definition excludes bitcoin mark-to-market"],
     ["Contracted AI leases", "~949 MW, ~US$26.6B", "", "Debt ~US$7.7B"]],
    conf="Low", primary="Lease NPV less debt")

# 13 HPS.A - Hammond Power (CAD)
eps27 = 3.13 * 4 * 1.05
put("HPS.A", 193.23, eps27 * 16, 14.0 * 20, 11.0 * 12,
    ["Q3 2026 adjusted EPS C$3.13 (first quarter with AEG); annualized C$12.52.",
     f"2027E adjusted EPS = C$12.52 x 1.05 = C${f(eps27)} (AEG synergies offset by tariff and copper costs).",
     f"Target P/E 16x = C${f(eps27*16)}.",
     "Bull: C$14.00 at 20x. Bear: C$11.00 at 12x if data centre orders slow."],
    [["Sales", "C$446.3M (Q3, +104%)", "~C$1.85B", "AEG adds scale"],
     ["Adjusted EBITDA", "C$84.0M (Q3)", "~C$340M", "Nearly tripled y/y"],
     ["Gross margin", "34.4% (Q3)", "~33%", "Pricing offset tariffs"],
     ["Adjusted EPS", "C$3.13 (Q3)", f"C${f(eps27)}", "Reported Q3 EPS C$2.33"]],
    primary="P/E on 2027E")

# 14 MDA - MDA Space (CAD)
def mda(e, m): return e * m / 162.17
put("MDA", 42.00, mda(400, 16), mda(420, 20), mda(370, 12),
    ["2026 guidance raised: revenue C$1.90B-1.95B, adjusted EBITDA C$355M-375M.",
     "2027E adjusted EBITDA C$400M (about 10% growth on backlog conversion). Net debt not found, so none is deducted.",
     f"Target EV/EBITDA 16x = C$6.4B over 162.2M shares = C${f(mda(400,16))}.",
     "Bull: C$420M at 20x. Bear: C$370M at 12x."],
    [["Revenue", "C$1.90-1.95B (guided)", "~C$2.1B", "Q3 C$498.1M, +21.5%"],
     ["Adjusted EBITDA", "C$355-375M (guided)", "C$400M", "Q3 margin 19.3%"],
     ["Backlog", "C$3.95B", "Needs new awards", "Down C$443.7M y/y; Lightspeed ~C$1.4B"],
     ["Free cash flow", "Neutral to negative (guided)", "", ""]],
    primary="EV/EBITDA")

# 15 ARA - Aclara (developer)
developer("ARA", 2.33, 248.19, lambda d: 2663 * 0.75, 0.35, 0, 0,
          ["Study basis: April 2026 Carina feasibility study, pre-tax NPV8 US$2,663M, pre-tax IRR 33.6%, construction capex US$780.9M.",
           "After-tax NPV approximated as 75% of pre-tax. Rare earth prices are held at the study's own deck, so bull and bear match base.",
           "Risk factor 0.35: construction permit expected Q3 2027, operations targeted 2029, financing not arranged. The Louisiana separation plant (about US$494M capex) is excluded."],
          [["Stage", "Feasibility complete", "Permitting", "Early works planned"],
           ["Carina capex", "US$780.9M", "", "Includes US$102.7M contingency"],
           ["Louisiana plant capex", "~US$494M", "", "Class 3 estimate"]], conf="Low")

# 16 FTG - Firan Technology (CAD)
def ftg(e, m): return (e * m + 3.9) / 25.17
put("FTG", 32.41, ftg(62, 13), ftg(66, 16), ftg(52, 9),
    ["Q3 2026 adjusted EBITDA C$15.1M (annualized about C$60M); trailing twelve months C$40.8M.",
     "2027E adjusted EBITDA C$62M, supported by backlog of C$220.7M and a 1.41 book-to-bill.",
     f"Target EV/EBITDA 13x plus net cash C$3.9M, over 25.2M shares = C${f(ftg(62,13))}.",
     "Bull: C$66M at 16x. Bear: C$52M at 9x."],
    [["Revenue", "C$64.1M (Q3, +34.3%)", "~C$265M", "Circuits +40%, Aerospace +18%"],
     ["Gross margin", "42.9% (Q3)", "~40%", "From 30.3% a year earlier"],
     ["Adjusted EBITDA", "C$15.1M (Q3)", "C$62M", "TTM C$40.8M"],
     ["Bookings", "C$90.2M (Q3, +75%)", "", "Backlog C$220.7M"]],
    primary="EV/EBITDA")

# 17 TMQ - Trilogy Metals (developer, 50% of Arctic)
developer("TMQ", 2.10, 181.36,
          lambda d: 1100 * (1 + 2.5 * 0.5 * (d["cu"] / 3.65 - 1)) * 0.5, 0.25, 0, 0,
          ["Study basis: Arctic feasibility NPV8 about US$1.1B (100% basis) at US$3.65/lb copper. Trilogy owns 50%.",
           "Re-pricing: copper is about half of revenue (zinc, lead, gold, silver are the rest); NPV assumed to move 2.5x the revenue change.",
           "Risk factor 0.25: federal Record of Decision targeted September 2028, investment decision around 2028, and the Ambler Road faces litigation. Bornite is not valued."],
          [["Stage", "Permitting (FAST-41)", "Record of Decision Sept 2028", "Section 404 application filed April 2026"],
           ["U.S. government stake", "10% for ~US$17.8M", "", "Payable when the road is built"],
           ["2026 program", "Fully funded", "", "With South32"]], conf="Low")

# 18 CEU - CES Energy (CAD)
def ceu(e, m): return (e * m - 480) / 210.86
put("CEU", 20.62, ceu(528, 8.5), ceu(560, 10), ceu(460, 6.5),
    ["Q3 2026 revenue C$784.8M (record); adjusted EBITDAC about C$140M at 17.8%, which management said was about 17% excluding one-time items.",
     "2027E revenue C$3.2B at 16.5% margin = C$528M EBITDAC.",
     "Net debt not disclosed in what I found; assumed C$480M (about 1.0x EBITDAC, at the low end of the 1.0-1.5x target).",
     f"Target EV/EBITDAC 8.5x less net debt, over 210.9M shares = C${f(ceu(528,8.5))}."],
    [["Revenue", "C$784.8M (Q3, +26%)", "C$3.2B", ""],
     ["Adjusted EBITDAC", "~C$140M (Q3)", "C$528M", "Margin above 15.5-16.5% target"],
     ["Free cash flow", "-C$8.4M (Q3)", "Positive", "Working capital build"],
     ["Net income", "C$73.3M (Q3, +81%)", "", "Dividend C$0.055/quarter"]],
    primary="EV/EBITDAC")

# 19 ARIS - Aris Mining (adjusted EPS US$1.42 for 9 months -> C$2.71 annualized)
producer("ARIS", 19.64, 206.7, 0.330, 2050, 0.70, 0.10, 0, eps_ttm_cad=cad(1.42 / 9 * 12), pe=9,
         adj_label=" (annualized company adjusted EPS)",
         extra_note="Net cash not found, so none is added. A 10% FCF yield and 9x P/E reflect Colombia risk.",
         fc=[["Gold production", "300-350koz (low end guided)", "~330koz", "YTD 217.3koz, +16%"],
             ["AISC", "US$2,039/oz (YTD)", "~US$2,050/oz", "Q3 US$2,174/oz"],
             ["Adjusted EBITDA", "US$144M (Q3)", "", "9 months US$535M"]])

# 20 IMG - IAMGOLD
producer("IMG", 24.64, 566.7, 0.770, 2190, 0.70, 0.075, 0, corp_usd_m=100,
         extra_note="Trailing EPS of -C$0.04 does not reflect Q3 net earnings of US$297M, so the cash flow method is used alone. The Côté royalty buyback (about US$525M) should lower future royalty costs, which is upside not included.",
         fc=[["Attributable production", "720-820koz (guided)", "~770koz", "Q3 186,900 oz"],
             ["AISC incl. royalties", "US$2,191/oz (YTD)", "~US$2,190/oz", "Excl. royalties US$1,821"],
             ["Net cash", "Net cash, US$1.6B liquidity", "", "Was US$800M+ net debt a year ago"]])

# 21 PPTA - Perpetua (developer)
developer("PPTA", 23.62, 125.10,
          lambda d: 3500 + (d["au"] - 3250) / 1250 * 2600, 0.55, 443.4, 0,
          ["Study basis: Technical Report Summary dated Dec 31, 2025: unlevered after-tax NPV5 US$3.5B at US$3,250 gold and US$6.1B at US$4,500, with US$10/lb antimony; initial capital US$2.576B.",
           "Risk factor 0.55: EXIM loan of up to US$2.9B now expected to close Q1 2027 rather than 2026, an injunction motion is pending, and first production is targeted for late 2029.",
           "Cash: US$443.4M at September 30, 2026."],
          [["Stage", "Early construction", "Loan closing Q1 2027", "Worker housing, access road"],
           ["Initial capital", "US$2.576B", "", "Up from US$2.215B in Feb 2025"],
           ["AISC (years 1-4)", "~US$498/oz", "", "Life of mine ~US$833/oz"]])

# 22 SKE - Skeena (developer, CAD study)
developer("SKE", 41.58, 125.64,
          lambda d: 2000 + (d["au"] - 1800) / 100 * 0.366 * 100 * 0.70 * 8.0 * FX, 0.85, 0, 715,
          ["Study basis: November 2023 definitive feasibility study, after-tax NPV5 C$2.0B at US$1,800 gold; about 366koz AuEq a year in years 1-10.",
           "Re-pricing: each US$100/oz adds about 366koz x US$100 x 0.70 x 8.0 (10-year annuity factor) = US$205M, or about C$293M.",
           "Risk factor 0.85: more than 80% complete at Oct 31, initial production Q2 2027.",
           "Less about C$715M (US$500M) of note financing drawn for construction; the exact balance is not confirmed."],
          [["Construction", ">80% complete (Oct 31)", "Initial production Q2 2027", "Commercial production Q3 2027"],
           ["Pre-production capex", "C$713M (2023 DFS)", "", "~US$305M spent by end of 2025"],
           ["Annual production", "", "Ramp-up", "~366koz AuEq/yr in years 1-10"]], cur="CAD")

# 23 LUG - Lundin Gold
producer("LUG", 93.67, 241.6, 0.500, 1037, 0.60, 0.06, 573.6, eps_ttm_cad=5.98, pe=15,
         extra_note="Tax factor 0.60 reflects Ecuador royalties, worker profit share and income tax. Cash of US$573.6M is added; no debt was found.",
         fc=[["Gold production", "475-525koz (guided)", "~500koz", "Q3 record 153,736 oz; Q4 lowest of year"],
             ["AISC", "US$1,037/oz (Q3)", "~US$1,050/oz", "Cash cost US$862/oz"],
             ["Free cash flow", "US$330.9M (Q3)", "~US$830M", "At US$3,800 gold"],
             ["Dividend", "US$1.14/share declared for Q4", "", "Ex-date Dec 8, 2026"]])

# 24 USA - Americas Gold and Silver
producer("USA", 3.14, 341.87, 3.20, 41.0, 0.70, 0.10, 0, kind="silver",
         extra_note="Trailing EPS is negative. AISC of US$41/oz sits between the year-to-date US$39.16 and Q3 US$42.94. At US$46 silver the margin is thin, so value is very sensitive to the silver price and to Galena costs. Antimony is not valued.",
         conf="Low",
         fc=[["Silver production", "800,458 oz (Q3, record)", "~3.2Moz", "Galena 384,579 oz"],
             ["AISC", "US$42.94/oz (Q3)", "~US$41/oz", "Above the US$30-35 guidance range"],
             ["Revenue", "US$51.4M (Q3, +68%)", "", "Adjusted EBITDA US$9.3M"]])

# 25 TSAT - Telesat: not rated
R["TSAT"] = dict(price=62.79, tgt=None, bull=None, bear=None, up=None, rating="Not rated", conf="Low", spec=False,
    method=["No price target. The quote feed shows only 13.9M shares, which looks like one listed class, so I could not confirm the full share count.",
            "Net debt was not found, and C$2.4B of GEO debt is due in December 2026 with refinancing still in progress. Without those two inputs a per-share value would be a guess.",
            "What is known: GEO guidance C$300M-320M revenue and C$210M-230M adjusted EBITDA; Lightspeed backlog about C$5.6B; cash about C$814M and about C$1.5B of undrawn Lightspeed financing."],
    fc=[["Revenue", "C$81M (Q3, -20%)", "", "GEO guidance C$300-320M"],
        ["Adjusted EBITDA", "C$12M (Q3, -74%)", "", "GEO guidance C$210-230M"],
        ["Lightspeed spend", "C$1.1-1.3B (2026 guided)", "", "Cut from C$1.3-1.5B"],
        ["Net loss", "C$157M (Q3)", "", "Warrant fair value charge C$90M"]],
    primary="Not rated")

# 26 VLE - Valeura (USD)
def vle(brent, mult):
    cfo = 374.4 + 8.0e6 * (brent - 97.4) * 0.5 / 1e6
    return cad(cfo * mult + 384.9) / 106.21, cfo
b, bu, be, s9 = vle(85, 3.0), vle(100, 3.5), vle(70, 2.5), vle(97.8, 3.0)
SEP9["VLE"] = s9[0]
put("VLE", 12.95, b[0], bu[0], be[0],
    ["Q3 2026 adjusted cash flow from operations US$93.6M at US$97.4/bbl realized; annualized US$374M.",
     f"2027E at US$85 Brent: 8.0M bbl/yr x price change x 0.5 (Thai tax and royalty take, my assumption) = US${f(b[1],0)}M.",
     f"Target 3.0x cash flow plus net cash US$384.9M, over 106.2M shares = C${f(b[0])}.",
     "Bull: US$100 Brent at 3.5x. Bear: US$70 at 2.5x."],
    [["Production", "22,128 bbl/d (Q3)", "~22,000 bbl/d", "2026 guidance 20.0-22.0 thousand bbl/d"],
     ["Revenue", "US$196.1M (Q3, +26%)", "~US$700M", ""],
     ["Adjusted cash flow", "US$93.6M (Q3)", f"US${f(b[1],0)}M", "Opex guidance raised to US$225-235M"],
     ["Net cash", "US$384.9M, no debt", "Higher", ""]],
    primary="EV / cash flow")

# 27 EXE - Extendicare (CAD)
put("EXE", 28.90, 1.95 * 16, 2.05 * 18, 1.80 * 13,
    ["Q3 2026 AFFO about C$0.45 per diluted share; annualized C$1.80.",
     "2027E AFFO per share C$1.95 (about 8% growth from home health volumes and a full year of CBI).",
     f"Target P/AFFO 16x = C${f(1.95*16)}.",
     "Bull: C$2.05 at 18x. Bear: C$1.80 at 13x if Ontario funding tightens."],
    [["Adjusted EBITDA", "C$69.2M (Q3, ex out-of-period, +47.7%)", "~C$290M", "CBI contributed C$19.6M"],
     ["Home health volumes", "79,557 ADV (Q3, +111.5%)", "", "Organic +18.8%"],
     ["AFFO per share", "~C$0.45 (Q3)", "C$1.95", "+~30% y/y"],
     ["Debt / EBITDA", "~2.3x (pro forma)", "", ""]],
    primary="P/AFFO")

# 28 K - Kinross
producer("K", 28.39, 1178.04, 1.80, 1900, 0.70, 0.075, 1900, eps_ttm_cad=3.76, pe=12,
         extra_note="Production uses 1.80M oz for 2027 (company said 2027 will be 2-3% below the prior low end). AISC uses 2026 guidance of US$1,850-1,900. Net cash US$1.9B. Great Bear growth capex is not deducted.",
         fc=[["Production", "1.84-1.86M AuEq oz (guided)", "~1.80M oz", "Q3 424,693 oz"],
             ["AISC", "US$1,850-1,900/oz (guided)", "~US$1,900/oz", "Q3 US$1,947/oz"],
             ["Free cash flow", "US$1,845.6M (9 months)", "", "Q3 US$281.3M"],
             ["Capital returns", "50% of FCF (raised from 40%)", "", "US$950M+ returned in 2026"]])

# 29 DPM - DPM Metals
producer("DPM", 46.76, 219.37, 0.400, 1150, 0.70, 0.075, 839, eps_ttm_cad=4.38, pe=12,
         extra_note="AISC US$1,150 is a blend of Vareš (US$767/GEO in Q3) and Chelopech (US$1,460). Cash US$839M, no debt.",
         fc=[["Production", "High end of guidance", "~400k GEO", "Q3 95,917 GEO; YTD 282,649"],
             ["Free cash flow", "US$179.5M (Q3)", "~US$740M", "YTD US$610.1M"],
             ["Adjusted EPS", "US$0.66 (Q3)", "", "Adjusted net earnings US$144M"]])

# 30 HBM - Hudbay (USD EPS 1.71)
vals = {}
for k, d in DECKS.items():
    d_eps = ((d["cu"] - TTM["cu"]) * 124e3 * LB_PER_T + (d["au"] - TTM["au"]) * 245e3) * 0.70 / 444.15e6
    eps27 = 1.71 + d_eps
    vals[k] = cad(eps27) * {"base": 13, "bull": 15, "bear": 10}.get(k, 13), eps27, d_eps
b = vals["base"]
SEP9["HBM"] = vals["sep9"][0]
put("HBM", 26.46, b[0], vals["bull"][0], vals["bear"][0],
    [f"Trailing EPS US$1.71. 2027E adjusts for copper at US$6.00/lb against an assumed US$6.10 trailing realized price (124kt copper) and gold at US$3,800 (245koz) = {f(b[2])}.",
     f"2027E EPS = US${f(b[1])} = C${f(cad(b[1]))}; target P/E 13x (premium for Copper World growth) = C${f(b[0])}.",
     "Copper futures were about US$6.00/lb in mid-November 2026 (a five-month low). Bull: US$6.75 at 15x. Bear: US$5.25 at 10x."],
    [["Copper production", "110-138kt (guided)", "~124kt", "Q3 30,152t"],
     ["Gold production", "217-272koz (guided)", "~245koz", "Q3 69,513 oz"],
     ["Cash cost", "US$(0.55)-(0.35)/lb (guided)", "", "Negative after by-product credits"],
     ["Copper World", "Investment decision approved", "Construction", "First production H2 2029; capex ~US$2.1B"]],
    primary="P/E on 2027E")

for _t, _v in SEP9.items(): R[_t]["sep9"] = round(max(_v, 0), 2)
json.dump(R, open(sys.argv[1], "w"), indent=1)
for t, r in R.items():
    print(f"{t:6} px {r['price']:7.2f}  tgt {str(r['tgt']):>8}  "
          f"bull {r['bull']}  bear {r['bear']}  up {'' if r['up'] is None else round(r['up']*100,1)}%  {r['rating']}  {r['conf']}")
