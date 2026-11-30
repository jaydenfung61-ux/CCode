"""Qualitative sections for each company. Facts come from Q3 2026 releases found this session."""

SECTOR = {
 "CLS": "tech", "MAU": "gold", "TNZ": "energy", "VNP": "tech", "ASM": "silver", "DSV": "gold",
 "ABRA": "silver", "GMIN": "gold", "BDT": "ind", "FDY": "copper", "APM": "silver", "HUT": "tech",
 "HPS.A": "ind", "MDA": "tech", "ARA": "copper", "FTG": "tech", "TMQ": "copper", "CEU": "energy",
 "ARIS": "gold", "IMG": "gold", "PPTA": "gold", "SKE": "gold", "LUG": "gold", "USA": "silver",
 "TSAT": "tech", "VLE": "energy", "EXE": "ind", "K": "gold", "DPM": "gold", "HBM": "copper",
}

INDUSTRY = {
 "gold": "Gold fell to a 14-month low below US$3,800 in mid-November as the dollar firmed on expected Fed rate increases. Even so, at US$3,800 most producers earn wide margins: typical all-in sustaining costs on this list run from about US$1,040 (Lundin Gold) to about US$2,300 (Discovery). Central bank buying remained strong in 2026. The main sector risk is that cost inflation (energy, contractors, royalties linked to the gold price) keeps eroding margins as the metal price falls.",
 "silver": "Silver is about 60% below its January 26 record of US$121.65 and near US$46. Silver miners carry more operating leverage than gold miners because their costs per ounce are a larger share of the price. Several silver names on this list now have all-in costs close to the spot price, which leaves little margin for error. The Silver Institute still projected a 2026 deficit.",
 "copper": "Copper hit a six-month low in mid-November 2026, and base metal miners sold off with gold. Long-term demand from electrification and grid spending is intact, and U.S. policy is supporting domestic supply. Explorers and developers depend on equity markets for funding, and those markets have tightened.",
 "energy": "Oil prices were volatile in 2026 around Persian Gulf supply risks; Brent traded near US$92 in mid-November. European gas prices also spiked on Hormuz risk. Producers with net cash and low decline rates are better placed if prices normalize.",
 "tech": "The AI infrastructure trade sold off in October and November after disappointing results at large U.S. tech companies, and the TSX technology sector fell with it. Spending commitments from hyperscalers remain large, but investors now demand proof of returns. Space and defence names held up better, supported by government budgets.",
 "ind": "Canadian infrastructure, defence and electrification spending supports construction and electrical equipment demand. The risks are cost overruns on fixed-price contracts, tariffs on cross-border trade, and high valuations after a strong run.",
}

T = {}

T["CLS"] = dict(
 thesis=["The market is pricing Celestica at about 9.5x its own 2027 EPS guidance of US$21.50. Even after a 10% haircut, the shares look cheap for a company growing revenue about 90%.",
         "Results keep beating guidance: Q3 revenue of US$5.83B (+83%) and adjusted EPS of US$3.30 were both above the top of the range.",
         "The concern is cash, not growth. Free cash flow guidance was cut to about US$460M and 2027 capex will be US$1.5B to US$2.0B, so the stock needs proof that this spending earns a return."],
 fin="Revenue is accelerating: up 83% in Q3 2026 to US$5.83B, with 2026 guided to US$21.0B and 2027 to US$40.0B. Adjusted operating margin was 8.5% in Q3 and is guided to a record 9.0% in 2027. The weak spot is cash conversion: inventory and working capital needs pushed 2026 free cash flow guidance down to about US$460M.",
 catalysts=[["Jan 27, 2027", "Q4 2026 results and confirmation of 2027 guidance"], ["2027", "Hyperscaler capex announcements"], ["2027", "Capex spend against the US$1.5B-2.0B plan"]],
 risks=["Heavy concentration in a few hyperscale customers.", "A pause in AI capex would hit revenue and the multiple together.", "Higher capex and working capital lower near-term free cash flow.", "Guidance of US$40B revenue in 2027 leaves little room for execution slips."],
 mgmt="Management has beaten its own guidance repeatedly through the AI build-out and held an Investor and Analyst Day alongside Q3 results. Insider ownership and executive pay were not reviewed in this session; see the latest management information circular.")

T["MAU"] = dict(
 thesis=["Koné is on budget and ahead of schedule, with first gold through the oxide circuit targeted for Q4 2026.",
         "At US$3,800 gold, the company's own study economics support roughly today's share price after a modest construction discount, so the easy re-rating has happened.",
         "Upside from here depends on a clean start-up and exploration growth around Koné, which this target does not value."],
 fin="Pre-revenue. US$686.0M of construction capital was committed at June 30, 2026, against total estimates that range from US$712M to about US$860M depending on the source. The 2024 study shows 300koz+ a year in the first eight years at life-of-mine AISC of US$998/oz.",
 catalysts=[["Q4 2026", "First gold pour at Koné"], ["H1 2027", "Commercial production and first quarterly cash flow"], ["2027", "Exploration results and resource updates"]],
 risks=["Start-up problems in the first year of operation.", "Côte d'Ivoire jurisdiction risk.", "Full exposure to the gold price with no cash flow yet.", "Construction cost overrun versus the higher capex estimates."],
 mgmt="Backed by the Lundin Group, which has a record of building and running mines (Lundin Gold's Fruta del Norte). Insider ownership and pay were not reviewed in this session.")

T["TNZ"] = dict(
 thesis=["Funds flow jumped to C$131.3M in Q3 (C$3.97/share), so the stock trades under 3x annualized cash flow.",
         "That cash flow was earned at elevated European gas prices. If Dutch gas normalizes, earnings fall sharply, which explains the low multiple.",
         "On a normalized basis the shares still look fully valued, and net debt rose with the NAM contingent payment."],
 fin="Production hit a record 22,122 boe/d in Q3 2026, up 29% from Q2 and 42% from Q4 2025. Funds flow was C$131.3M after C$54.4M of realized hedging losses. Net debt ended at C$366.1M. The company posted a Q3 net loss of C$74.3M against Q2 net income of C$89.0M.",
 catalysts=[["Nov 4, 2026", "2027 guidance and long-range plan published with Q3 (figures not reviewed here)"], ["Early 2027", "Q4 2026 results (date not confirmed)"], ["2027", "European gas price path and hedge roll-off"]],
 risks=["European gas prices.", "Contingent consideration owed on the NAM acquisition.", "Decommissioning liabilities on mature North Sea fields.", "Downtime on non-operated assets (about 1,100 boe/d lost in August)."],
 mgmt="Management has a record of buying assets cheaply from majors and buying back stock. Insider ownership and pay were not reviewed in this session.")

T["VNP"] = dict(
 thesis=["Q3 beat estimates (EPS US$0.20 vs US$0.16) and management expects the high end of its 2026 EBITDA range of US$100M-105M.",
         "Growth is real, but the shares trade near 20x 2026 EBITDA after rising 33% since the list was published.",
         "Gross margin fell to 31.4% from 36.9%, so EBITDA is growing far slower (7% in Q3) than revenue (30%)."],
 fin="Revenue rose 30% to US$136.4M in Q3 2026, led by Specialty Semiconductors and Performance Materials. Adjusted EBITDA rose 7% to US$31.1M; nine-month EBITDA is US$86.8M. Net debt fell to US$32.4M (0.31x EBITDA) from US$50.3M at the end of 2025.",
 catalysts=[["Early 2027", "Q4 results and 2027 guidance (date not confirmed)"], ["2027", "Utah expansion and space solar capacity"], ["2027", "CEO succession"]],
 risks=["Valuation leaves no room for a miss.", "Margin pressure from input costs.", "Customer concentration in space solar and with First Solar.", "Germanium supply is largely controlled by China."],
 mgmt="Q3 results came with a CEO succession plan. Insider buying was reported earlier in 2026. Executive pay was not reviewed in this session.")

T["ASM"] = dict(
 thesis=["Avino lowered 2026 guidance to 2.2-2.5Moz AgEq and expects the low end or below.",
         "At US$46 silver, earnings and cash flow fall well below what the share price implies, even allowing for La Preciosa.",
         "This is a small, high-cost producer with full silver exposure; the stock tracks silver with about 1.4x leverage."],
 fin="Q3 2026 production was 582,836 oz AgEq (303,189 oz silver, 1,732 oz gold, 1.1M lb copper). La Preciosa contributed 105,867 oz AgEq, up 5% from Q2. Q3 AISC, revenue and cash were not in the results I found.",
 catalysts=[["Jan 2027", "Q4 production results (date not confirmed)"], ["2027", "La Preciosa ramp-up"], ["Any time", "Silver price"]],
 risks=["Silver price.", "Small scale and missed guidance.", "Mexican permitting and tax policy.", "Possible equity dilution to fund growth."],
 mgmt="Management is targeting 75% of output from silver over time. Insider ownership and pay were not reviewed in this session.")

T["DSV"] = dict(
 thesis=["Record Q3 gold output (70,564 oz) and US$86.9M of free cash flow show the Porcupine purchase is working.",
         "Costs are the issue: Q3 AISC was US$2,293/oz, above guidance, which leaves a thinner margin than peers at US$3,800 gold.",
         "Kidd Operations, bought June 1, 2026, adds base metal revenue that is not in this target."],
 fin="Q3 2026 revenue was US$371.4M, of which US$299.1M was Porcupine gold and the rest Kidd concentrate. Operating cash flow was US$203.3M and free cash flow US$86.9M. Cash was US$450.7M with total liquidity of US$844.2M. Operating cash costs of US$1,470/oz were above the US$1,250-1,400 guidance range.",
 catalysts=[["Q4 2026", "Back-half weighted production needed to reach 260-300koz"], ["Early 2027", "2027 guidance"], ["2027", "Cordero (budget cut in Q3)"]],
 risks=["Cost control at a large older complex.", "Integration of Kidd.", "Gold price.", "Delays at Cordero after the budget cut."],
 mgmt="The company renamed itself Discovery Mining as it became a producer. Insider ownership and pay were not reviewed in this session.")

T["ABRA"] = dict(
 thesis=["The June 2026 feasibility study values Diablillos at US$3.0B after tax, against a market value of about US$1.1B.",
         "The gap reflects real hurdles: US$722M of construction capital to raise, an Argentine jurisdiction, and a silver price that has fallen.",
         "A Buy rating here is speculative. The risk factor of 0.45 assumes financing is achievable."],
 fin="Pre-revenue. Initial capex is US$722M including US$98M contingency, up about one-third from the 2024 study. The company raised C$45M and then C$50M plus a private placement in 2026. Cash balance not found.",
 catalysts=[["Q2 2027", "Final investment decision"], ["2027", "Construction financing package"], ["Ongoing", "Worley engineering work"]],
 risks=["Financing and dilution.", "Argentine policy reversal.", "Silver price.", "Capex inflation."],
 mgmt="Management has delivered studies on schedule and raised equity twice in 2026. Insider ownership and pay were not reviewed in this session.")

T["GMIN"] = dict(
 thesis=["A strong operator: Tocantinzinho produced 44,960 oz in Q3 at AISC of US$1,591, and Oko West is on schedule and budget.",
         "The share price already values Oko West above what its own study supports at US$3,800 gold, so the valuation is stretched.",
         "Upside would come from resource growth at Oko West or a higher gold price, not from the current plan."],
 fin="Q3 2026 free cash flow was US$80M on total capex of US$172M, with US$133M going to Oko West. Cash ended at US$137M. Tocantinzinho is tracking the midpoint of 160-190koz guidance. Net debt was not found.",
 catalysts=[["H2 2027", "First gold at Oko West"], ["2027", "Oko West resource updates"], ["Early 2027", "2027 guidance"]],
 risks=["Oko West construction in Guyana, a newer mining jurisdiction.", "Funding the build from cash flow at a lower gold price.", "Valuation."],
 mgmt="The G Mining team built Tocantinzinho on time and on budget, which is why the market pays a premium. Insider ownership and pay were not reviewed in this session.")

T["BDT"] = dict(
 thesis=["Q3 was a record: revenue up 36.7% and adjusted EBITDA above C$100M at an 8.2% margin.",
         "Backlog of about C$13B (C$6.4B firm plus C$6.6B pending) supports raised 2027 guidance of C$4.9B-5.1B.",
         "The shares price much of this in at about 11x 2027 EBITDA, which is full for a contractor."],
 fin="Q3 2026 revenue was C$1,300.9M (+36.7%) and adjusted EBITDA C$106.3M (8.2% margin vs 7.0% a year earlier). Nine-month margin is 6.9%. Adjusted net debt is 0.76x trailing EBITDA, with C$268M of cash and C$476.5M of undrawn credit.",
 catalysts=[["Early 2027", "Q4 results"], ["2027", "Progress toward the 8% EBITDA margin target"], ["2027", "Defence and infrastructure contract awards"]],
 risks=["Fixed-price contract losses.", "Margin target already in the price.", "Labour costs.", "Government spending timing."],
 mgmt="Management has lifted margins steadily and raised the 2027 outlook. Insider ownership and pay were not reviewed in this session.")

T["FDY"] = dict(
 thesis=["Copper Creek is a large U.S. copper resource, which carries strategic value under domestic supply policy.",
         "The latest economics are a 2023 PEA with a 15.6% IRR. Even re-priced to US$6.00 copper, risked value sits about a quarter below the share price.",
         "The market is paying for an updated study and resource growth that have not been published."],
 fin="Pre-revenue. Q1 2026 net loss about C$9.9M. The 2023 PEA shows US$798M initial capex and life-of-mine AISC of US$1.85/lb. Cash not found.",
 catalysts=[["Not dated", "Updated economic study"], ["2027", "Drill results"], ["Any time", "Copper price and U.S. policy"]],
 risks=["Dilution to fund studies.", "Copper price.", "Long time to production.", "Old study economics."],
 mgmt="Insider ownership, management record and pay were not reviewed in this session.")

T["APM"] = dict(
 thesis=["Revenue of US$196.6M and net income of US$32.3M in Q3 put the stock at about 4x trailing earnings.",
         "Even with lower silver and a heavy Bolivia discount (12% FCF yield, 8x P/E), the model gives about 26% upside.",
         "Cost pressure is real: Golden Queen AISC rose to US$2,216/oz and San Bartolomé's gross margin fell to 28.6%."],
 fin="Q3 2026 production was 27,262 GEO (+6%), revenue about US$196.6M, net income US$32.3M. Free cash flow was reported at US$69.8M. 2026 guidance narrowed to 101,000-109,000 GEO. San Bartolomé silver guidance rose to 4.8-5.2Moz; Golden Queen gold guidance fell to 37,000-40,000 oz.",
 catalysts=[["Early 2027", "2027 guidance"], ["2027", "Capital return plans"], ["2027", "Golden Queen cost improvement"]],
 risks=["Bolivian jurisdiction risk.", "Silver price.", "Ore purchase costs at San Bartolomé.", "Diesel and mining costs at Golden Queen."],
 mgmt="Shareholders approved Stephen Altmann as a director at the June 30, 2026 AGM. Insider ownership and pay were not reviewed in this session.")

T["HUT"] = dict(
 thesis=["Contracted AI leases of about 949 MW and US$26.6B are a large, visible revenue base.",
         "Debt of about US$7.7B against Q3 adjusted EBITDA of US$33M means the value depends entirely on the leases starting on time.",
         "Permitting at the 1,000 MW Nueces County site is the key swing factor. After a 62% fall the stock is near the model's value."],
 fin="Q3 2026 revenue fell to US$71.1M from US$83.5M after the Traditional Cloud sale. Adjusted EBITDA rose to US$33.0M on a new definition that excludes bitcoin mark-to-market. Bitcoin sales funded US$250M of buybacks (3.34M shares) in Q3 and October.",
 catalysts=[["Not dated", "Nueces County, Texas permitting decision"], ["2027", "AI lease commencements"], ["Early 2027", "Q4 results"]],
 risks=["Permitting delays.", "Leverage.", "Build cost overruns.", "Bitcoin price for the mining segment."],
 mgmt="Management used bitcoin holdings to buy back stock. Insider ownership and pay were not reviewed in this session.")

T["HPS.A"] = dict(
 thesis=["The AEG acquisition doubled sales (Q3 C$446.3M) and nearly tripled adjusted EBITDA to C$84.0M.",
         "Gross margin rose to 34.4%, showing pricing power despite tariffs and higher copper costs.",
         "Backlog dipped 3.8% from Q2, which is the market's worry. At about 15x 2027E EPS the shares are fairly valued."],
 fin="Q3 2026 net earnings were C$27.7M (C$2.33/share); adjusted EPS doubled to C$3.13. Results included C$10.3M of acquisition costs and C$8.2M of FX losses. Power Magnetics backlog was up about 61% year over year but down 3.8% from Q2.",
 catalysts=[["Q4 2026", "AEG integration"], ["Early 2027", "Q4 results and order trends"], ["2027", "Data centre order flow"]],
 risks=["AEG integration.", "Tariffs on U.S. sales.", "Slower data centre orders.", "Copper and aluminium costs."],
 mgmt="Management told investors it must complete AEG integration in Q4. Insider ownership and pay were not reviewed in this session.")

T["MDA"] = dict(
 thesis=["2026 guidance was raised: revenue C$1.90B-1.95B, adjusted EBITDA C$355M-375M.",
         "Backlog fell C$443.7M year over year to C$3.95B because revenue is converting faster than new awards arrive.",
         "At about 19x 2026 EBITDA the valuation needs new constellation wins."],
 fin="Q3 2026 revenue was C$498.1M (+21.5%), adjusted EBITDA C$96.0M (+15.9%) at a 19.3% margin. Nine-month revenue C$1,460.8M (+28.8%). Free cash flow guidance remains neutral to negative. About C$1.4B of backlog is Telesat Lightspeed.",
 catalysts=[["2027", "New satellite constellation awards"], ["Early 2027", "2027 guidance"], ["2027-2028", "Lightspeed delivery milestones"]],
 risks=["Backlog decline.", "Fixed-price programme overruns.", "Customer concentration (Telesat).", "Negative free cash flow."],
 mgmt="Management raised guidance twice in 2026. Insider ownership and pay were not reviewed in this session.")

T["ARA"] = dict(
 thesis=["Heavy rare earths outside China are strategically scarce, and Carina's study shows a US$2.66B pre-tax NPV.",
         "The market values the company at about US$400M, far below a risked value, but the path to production runs through permits in 2027 and operations in 2029.",
         "A speculative Buy: high potential, but financing and processing at scale are unproven."],
 fin="Pre-revenue. Carina construction capex is US$780.9M (up US$100.4M from the pre-feasibility study). Louisiana separation plant capex is about US$494M. Cash not found.",
 catalysts=[["Q3 2027", "Carina construction permit"], ["2027", "Financing or government support"], ["2029", "Target start of operations"]],
 risks=["Financing more than US$1.2B of combined capex.", "Rare earth prices set by Chinese supply.", "Processing technology at scale.", "Brazilian permitting."],
 mgmt="Insider ownership, management record and pay were not reviewed in this session.")

T["FTG"] = dict(
 thesis=["Q3 was transformative: revenue +34.3%, gross margin 42.9%, and adjusted EBITDA nearly doubled to C$15.1M.",
         "Bookings rose 75% to C$90.2M (book-to-bill 1.41) and backlog reached C$220.7M, supporting further growth.",
         "After a 64% rise since September, the shares now price in that growth at about 13x 2027E EBITDA."],
 fin="Q3 2026 revenue was C$64.1M; Circuits +40%, Aerospace +18%. Adjusted EBITDA C$15.1M (TTM C$40.8M). Net cash C$3.9M after paying off all commercial loans in the quarter. Note: the release shows adjusted net earnings of C$10.3M in its table but C$2.8M in the text; the table figure appears correct.",
 catalysts=[["Early 2027", "Q4 FY2026 results (date not confirmed)"], ["2027", "Defence order flow"], ["2027", "Capacity additions"]],
 risks=["Small and less liquid.", "Valuation after the re-rating.", "Defence budget timing.", "Customer concentration."],
 mgmt="Management cleared commercial debt from operating cash. Insider ownership and pay were not reviewed in this session.")

T["TMQ"] = dict(
 thesis=["U.S. government support is real: a 10% stake for about US$17.8M once the Ambler Road is built, and FAST-41 permitting.",
         "The timeline is long. The Record of Decision is targeted for September 2028, and the road still faces litigation.",
         "Risked value of Trilogy's 50% share is below the share price even after the 79% fall from the October 2025 spike."],
 fin="Pre-revenue. The 2026 program with South32 is fully funded. The latest Arctic study shows about US$1.1B NPV8 (100% basis) at US$3.65 copper; capital intensity of about US$10,600/t CuEq is in the lowest global quartile.",
 catalysts=[["Sept 2028", "Federal Record of Decision"], ["~2028", "Investment decision"], ["Ongoing", "Ambler Road court rulings"]],
 risks=["Ambler Road litigation and opposition from Indigenous communities and environmental groups.", "Long time to production.", "Policy reversal after U.S. elections.", "Copper and zinc prices."],
 mgmt="50/50 joint venture with South32 through Ambler Metals. Insider ownership and pay were not reviewed in this session.")

T["CEU"] = dict(
 thesis=["Record Q3 revenue (C$784.8M, +26%) and net income up 81% show market share gains.",
         "Margins were above target partly because of one-time inventory revaluation; management guided to low- to mid-17% underlying.",
         "The stock is 6% off its high and fairly valued at about 9x EBITDAC."],
 fin="Adjusted EBITDAC about C$140M in Q3 (17.8% margin). Funds flow from operations was a record C$128.4M, but free cash flow was -C$8.4M because working capital rose. 2026 capex about C$100M. The company bought back 12.2M shares under its 2025 program.",
 catalysts=[["Dec 31, 2026", "Ex-dividend C$0.055"], ["Early 2027", "Q4 results"], ["2027", "Growth strategy execution"]],
 risks=["North American drilling activity.", "Working capital absorbing cash.", "Valuation."],
 mgmt="Management has a long record of buybacks and steady dividends. Insider ownership and pay were not reviewed in this session.")

T["ARIS"] = dict(
 thesis=["Aris produced 217.3koz in nine months (+16%) and generated US$535M of adjusted EBITDA.",
         "At US$3,800 gold and a heavy Colombia discount, the stock still screens about 20% undervalued.",
         "Execution matters: the company is targeting the low end of 2026 guidance and needs 83koz in Q4."],
 fin="Q3 2026 revenue was US$287M at a realized US$4,205/oz. Consolidated AISC was US$2,174/oz in Q3 and US$2,039 year to date. Segovia produced 63.4koz and Marmato 5.8koz. Combined AISC margin fell 18% to US$128.8M. Net debt and cash were not found.",
 catalysts=[["Q4 2026", "83koz needed to reach low end of guidance"], ["2027", "Marmato expansion ramp-up"], ["2027", "Soto Norte progress"]],
 risks=["Colombian security and politics.", "Missing guidance.", "Rising costs.", "Gold price."],
 mgmt="Insider ownership, management record and pay were not reviewed in this session.")

T["IMG"] = dict(
 thesis=["IAMGOLD moved to a net cash position from over US$800M of net debt a year ago.",
         "The Côté royalty buyback (about US$525M) should lower future costs, which this target does not include.",
         "Côté is still running at the low end of guidance with AISC of US$2,056, so the stock is fairly valued until that improves."],
 fin="Q3 2026 attributable production was 186,900 oz (558,600 YTD). AISC including royalties was US$2,184 (US$2,191 YTD). Net earnings attributable were US$297.0M, and buybacks were US$134.7M. Liquidity is US$1.6B.",
 catalysts=[["Q4 2026", "Côté royalty buyback completion"], ["2027", "Côté throughput improvement"], ["Early 2027", "2027 guidance"]],
 risks=["Côté performance.", "Burkina Faso (Essakane) jurisdiction risk.", "Royalty and cost inflation.", "Gold price."],
 mgmt="Management prioritized debt repayment, then buybacks and the royalty buyback. Insider ownership and pay were not reviewed in this session.")

T["PPTA"] = dict(
 thesis=["Stibnite is the only planned large U.S. antimony source, backed by U.S. government financing of up to US$2.9B.",
         "The company's own study values it at US$3.5B after tax at US$3,250 gold; the market value is about US$2.1B.",
         "A speculative Buy: the loan closing slipped to Q1 2027 and an injunction motion is pending."],
 fin="Pre-revenue. Unrestricted cash US$443.4M at Sept 30, 2026. Initial capital rose to US$2.576B (from US$2.215B in Feb 2025). Early construction is under way (worker housing, access road). First production targeted late 2029.",
 catalysts=[["Q1 2027", "EXIM loan closing"], ["Pending", "Court ruling on the injunction motion"], ["2027", "Full construction start"]],
 risks=["Loan terms or amount could change.", "Litigation.", "Capex inflation.", "Long time to revenue."],
 mgmt="Strong government partnership: EXIM financing, Army and Idaho National Laboratory antimony pilot plant, DOTC funding. Insider ownership and pay were not reviewed in this session.")

T["SKE"] = dict(
 thesis=["Eskay Creek is more than 80% built, with 99% of procurement committed and initial production targeted for Q2 2027.",
         "Re-priced to US$3,800 gold, the 2023 study supports a value above today's price, even after construction debt.",
         "Upside is 14%, just short of a Buy. A clean start-up would likely close the gap."],
 fin="Pre-revenue. About US$305M of development spending was invested by end of 2025. Financing included about US$400M allocated to remaining construction. The 2023 study shows C$713M of pre-production capex. Q3 cash was not found.",
 catalysts=[["Q2 2027", "Initial production"], ["Q3 2027", "Commercial production"], ["Before start-up", "Permanent grid power and water infrastructure"]],
 risks=["Commissioning delays.", "Cost overruns in the final stretch.", "Debt service from 2027.", "Gold and silver prices."],
 mgmt="The company renamed itself Skeena Gold & Silver and appointed Sébastien Fortin as SVP Operations ahead of start-up. Insider ownership and pay were not reviewed in this session.")

T["LUG"] = dict(
 thesis=["Fruta del Norte is one of the best gold mines anywhere: record Q3 output of 153,736 oz at AISC of US$1,037.",
         "The company returns most of its cash: dividends of US$1.08/share were paid in Q3 and US$1.14 was declared for Q4.",
         "The shares already trade at a premium (about 17x 2027E EPS, about a 5% FCF yield), so the model gives a Hold."],
 fin="Q3 2026 gold sales were 148,326 oz at US$4,299/oz realized. Free cash flow was US$330.9M (US$1.37/share). Nine-month operating cash flow of US$872M was almost entirely paid out in dividends (US$832M). Cash was US$573.6M.",
 catalysts=[["Q4 2026", "Investment decision on FDNS and mill expansion"], ["Dec 8, 2026", "Ex-dividend US$1.14"], ["Q4 2026", "Lowest quarter of the year on grade"]],
 risks=["Single asset in Ecuador.", "Lower dividends at a lower gold price.", "Q4 grade dip."],
 mgmt="Part of the Lundin Group. The 2025 dividend policy was a US$0.30 quarterly minimum plus at least 50% of normalized FCF; it may have changed. Insider ownership and pay were not reviewed in this session.")

T["USA"] = dict(
 thesis=["Record Q3 silver output (800,458 oz) and revenue up 68% show progress at Cosalá.",
         "Q3 AISC of US$42.94/oz is close to a US$46 silver price, and Galena's AISC (about US$60) is above it.",
         "At current silver prices the business barely earns a margin, so the share price relies on cost cuts, expansion and antimony."],
 fin="Q3 2026 net revenue US$51.4M, adjusted EBITDA US$9.3M, adjusted loss US$4.9M, net loss about US$5.6M. Galena cash costs rose to US$44.31/oz from US$25.10 on contractor costs. Year-to-date AISC US$39.16 is above the US$30-35 guidance. Cash was not found.",
 catalysts=[["2027", "Galena cost reduction"], ["2027", "Galena expansion and antimony"], ["Any time", "Silver price"]],
 risks=["Silver price.", "Galena costs.", "Dilution.", "Execution of the turnaround."],
 mgmt="New management and investors recapitalized the company in 2025. Insider ownership and pay were not reviewed in this session.")

T["TSAT"] = dict(
 thesis=["Telesat has about C$5.6B of Lightspeed backlog and government-backed financing, so the constellation is funded.",
         "The GEO business is shrinking (Q3 revenue -20%, adjusted EBITDA -74%), and Lightspeed global service slipped to mid-2028.",
         "Not rated: about C$2.4B of GEO debt is due in December 2026 and the full share count could not be confirmed."],
 fin="Q3 2026 revenue C$81M, adjusted EBITDA C$12M, net loss C$157M (including a C$90M warrant charge). Lightspeed spending was C$368M in Q3; 2026 guidance cut to C$1.1B-1.3B. Cash about C$814M with about C$1.5B available under the Lightspeed facilities.",
 catalysts=[["Dec 2026", "C$2.4B GEO debt maturity and refinancing"], ["End Q1 2028", "Lightspeed high-latitude service"], ["End Q2 2028", "Lightspeed global service"]],
 risks=["Refinancing.", "Competition from Starlink and Amazon.", "Lightspeed delays.", "Declining GEO revenue."],
 mgmt="Lightspeed is backed by Canadian government financing. Management is working with advisers on the GEO refinancing. Insider ownership and pay were not reviewed in this session.")

T["VLE"] = dict(
 thesis=["Valeura has US$384.9M of net cash and no debt, about 40% of its market value.",
         "Even with Brent falling to US$85, cash flow supports a value well above the share price.",
         "Growth options include the Wassana redevelopment, Bussabong gas and the new Suraphi discovery."],
 fin="Q3 2026 production was 22,128 bbl/d (-4%), realized price US$97.4/bbl (+35%), revenue US$196.1M (+26%). Adjusted cash flow from operations US$93.6M, adjusted EBITDAX US$115.8M, free cash flow US$50.3M. Opex guidance raised to US$225M-235M.",
 catalysts=[["2027", "Wassana redevelopment"], ["2027", "Suraphi appraisal"], ["2027", "Bussabong gas development"]],
 risks=["Oil price.", "Mature field decline.", "Thai concession terms.", "Rising operating costs."],
 mgmt="Management has bought producing assets cheaply and kept the balance sheet debt-free. Insider ownership and pay were not reviewed in this session.")

T["EXE"] = dict(
 thesis=["Home health volumes more than doubled (+111.5%) after the April 2026 CBI acquisition, with 18.8% organic growth.",
         "AFFO per share rose about 30% and leverage fell to about 2.3x.",
         "A defensive compounder, fairly valued at about 15x AFFO."],
 fin="Q3 2026 adjusted EBITDA was C$69.2M excluding out-of-period items (+47.7%). AFFO about C$0.45 per diluted share. Long-term care revenue was flat at C$237.7M, with NOI of C$29.9M (12.6% margin). A C$53.7M reduction in unsecured borrowing lowered leverage.",
 catalysts=[["2027", "Ontario funding announcements"], ["2027", "CBI integration synergies"], ["Monthly", "Dividend"]],
 risks=["Government funding rates.", "Wage costs.", "Integration.", "Interest rates."],
 mgmt="Management moved to an asset-light model and completed a large acquisition. Insider ownership and pay were not reviewed in this session.")

T["K"] = dict(
 thesis=["Kinross trades at about 7x trailing earnings and a 10% free cash flow yield at US$3,800 gold, while returning 50% of FCF.",
         "Even the bear case (US$3,300 gold) values the shares above today's price, which suggests the market expects costs or production to worsen.",
         "Production guidance was cut (to 1.84M-1.86M oz) and Q3 AISC rose to US$1,947, so the Buy depends on costs stabilizing."],
 fin="Q3 2026 production 424,693 AuEq oz, in line with guidance. Attributable FCF was US$281.3M (US$391.4M before working capital), down from US$686.7M a year earlier. Nine-month FCF was US$1,845.6M. Net cash about US$1.9B. Buybacks of US$230M in Q3.",
 catalysts=[["Early 2027", "2027 guidance (expected 2-3% below prior low end)"], ["2027", "Great Bear construction"], ["Quarterly", "Buybacks and dividends"]],
 risks=["Cost inflation (Q3 AISC above full-year guidance).", "La Coipa and Round Mountain underperformance.", "Mauritania jurisdiction risk.", "Gold price."],
 mgmt="Management raised the capital return commitment to 50% of FCF and returned over US$950M in 2026. Insider ownership and pay were not reviewed in this session.")

T["DPM"] = dict(
 thesis=["Vareš reached commercial production in August, ahead of schedule, at AISC of US$767/GEO.",
         "US$839M of cash and no debt are about 12% of the market value.",
         "At about 12x 2027E EPS with growth, the model gives 23% upside."],
 fin="Q3 2026 production 95,917 GEO; free cash flow US$179.5M (+21%), YTD US$610.1M (+90%). Adjusted net earnings US$144M (US$0.66/share). Chelopech AISC US$1,460/GEO (about US$1,310 excluding a non-cash item). US$80.5M returned in Q3.",
 catalysts=[["Q4 2026", "High end of 2026 production guidance"], ["Dec 31, 2026", "Ex-dividend"], ["2027", "Vareš steady state"]],
 risks=["Vareš ramp-up and costs.", "Balkan jurisdiction risk.", "Ada Tepe end of life.", "Gold and zinc prices."],
 mgmt="Management delivered Vareš ahead of schedule after buying Adriatic Metals. Insider ownership and pay were not reviewed in this session.")

T["HBM"] = dict(
 thesis=["Record Q3 results and cost guidance improved again, to negative cash costs after by-product credits.",
         "Copper World is approved with Mitsubishi, targeting first production in H2 2029 and about 250kt of copper a year.",
         "Lower copper and gold prices offset the growth for now, so the shares are fairly valued."],
 fin="Q3 2026 copper 30,152t (+7% q/q) and gold 69,513 oz (+36% q/q). 2026 guidance 110kt-138kt copper and 217koz-272koz gold kept. Consolidated cash cost guidance narrowed to US$(0.55)-(0.35)/lb. Copper World: about US$2.1B initial capital, US$661M average annual EBITDA at US$5.00 copper. Q3 revenue, EBITDA and net debt not found.",
 catalysts=[["2027", "Copper World construction"], ["Early 2027", "2027 guidance"], ["Dec 1, 2026", "Ex-dividend"]],
 risks=["Peruvian social and political risk.", "Copper price.", "Copper World capex.", "Q3 EPS missed estimates."],
 mgmt="Partnered with Mitsubishi on Copper World to share capital. Insider ownership and pay were not reviewed in this session.")
