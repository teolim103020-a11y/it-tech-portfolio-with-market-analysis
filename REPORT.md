# Your ₩500,000,000 plan: ETFs, 20 strong companies, 20 high-risk companies, 15 themes

*11 December 2026. Research only, not financial advice. Show this to your parents and a licensed adviser before buying.*

## The answer first

**A plain world index fund is the best single choice if you have no special skill at picking stocks.** Across 64,000 stocks from 1990 to 2020, most single stocks did worse than cash, and just 2.4% of firms created all the net wealth (Bessembinder et al., FAJ 2023; grade B, not re-opened this session). My own simulation from last session found the same: a mix of index plus 17 stocks had a lower middle outcome than the index alone, unless the picks beat the market by about 0.8% a year (model-dependent, grade C). So the plan keeps most of the money in index funds and treats single companies as a smaller, deliberate bet.

**Suggested split (a judgment, not a computed optimum):**

| Part | Won | Share | What |
|---|---|---|---|
| Core index | ₩300,000,000 | 60% | One world fund (VT, or VWRA to avoid US estate tax: see below) |
| Strong companies | ₩150,000,000 | 30% | 10 of the Strong 20, ₩15,000,000 each (3% each) |
| High-risk companies | ₩50,000,000 | 10% | 5 of the High-risk 20, ₩10,000,000 each (2% each) |

**Buying order (one at a time, each in one go):**
1. The core index fund first (₩300M). It is most of the plan, and getting it in early matters most.
2. Strong companies next, one per purchase, from different themes (for example: one chip-equipment firm, one payment network, one software firm, one health firm, one Asian internet firm).
3. High-risk companies last, never more than ₩10M each.
4. Keep money waiting between purchases in a won deposit or money-market fund.

**Sensible rules that matter more than which names you pick:**
- No single company above 5% of the ₩500M (₩25M), and no theme above 25%.
- **Sell or trim if:** (1) a company's own reported sales shrink two years running; (2) it starts issuing lots of new shares (share count up more than 4% a year); (3) one holding grows past 10% of the whole plan (trim back to 5%). Do **not** sell just because the price fell; risky names on this list routinely fall 40–60%.

**Tax and ownership (your situation: Korean tax resident, money already yours, gift tax done):**
- US-listed shares and ETFs: Korea taxes yearly net gains above ₩2.5M at 22% (claim from KB securities, grade B; the official statute check was stopped before it finished).
- **US estate tax:** if you died while holding US-listed shares or VT, the US could take about 27% of a $380k holding ($102k; computed in `code/us_estate_tax.py` from IRS rates, grade B). Irish-listed VWRA avoids this at a small cost (about 0.3 percentage points a year less after tax in `code/vehicle_compare.py`). Ask an adviser which you should use for the core.
- Korean shares (SK hynix, Hanwha Aerospace) have no gains tax for small holders.

**Conflict of interest:** I am Claude, made by Anthropic. Anthropic is now listed (ANT); Amazon owns 14.6% and Google 13.4% of it (prospectus, grade A). I left Anthropic out. Neither Amazon nor Alphabet made either list, but both are inside the index funds.

## Where I disagree with Wall Street
The giants everyone owns (Microsoft, Alphabet, NVIDIA, TSMC, Meta, Visa) are good businesses, but none made the Strong 20. Their scores were 3.75–3.92 against a cut-off of 3.93, because their prices already assume a lot: free-cash-flow yields of 1–3%. You already own all of them through the index fund. The screen prefers quality companies whose prices fell or were never bid up: Adobe, ServiceNow and Booking.

## How the lists were made
- **Screen:** 722 companies worldwide (the top 500 by value plus fast-growing firms worth $15bn+). Rules were written first (`research/scoring_rules.md`): room to grow 25%, cash flow 20%, edge (margins) 20%, price 15%, debt 10%, share dilution 10%.
- **Data:** companiesmarketcap.com annual figures, fetched 10–11 Dec 2026 (grade B: a data aggregator, not the companies' own filings). Price swings come from one year of Yahoo prices.
- **Code:** `code/score.py`, `code/lists.py`, `code/vol.py`. Every one of the 685 drops is logged with a reason in `research/screen/drops.csv`:
  - 112 banks, insurers and property firms excluded up front;
  - 105 with too little data;
  - 53 commodity producers;
  - 47 in markets Korean retail can't easily buy;
  - the rest fell below the cut.
- **Fixes made by hand, each logged:**
  - stock splits removed from share counts;
  - Interactive Brokers, American Express and Dior removed (balance-sheet businesses or a duplicate);
  - PDD removed (share data inconsistent, plus China structure risk).
- **Strong 20:** highest total score; worth at least $50bn; free cash flow positive for 3 years; no more than 4 per sector.
- **High-risk 20:** fast sales growth, ranked on growth, margins, price and how much the share price swings; no more than 5 per sector; banks and brokers excluded.
- **Micron** missed the risky list only because five chip names ranked higher. Its 3-year average free cash flow is negative after the 2023 memory crash. Treat it as the first alternate.

## The Strong 20 (steady compounders, bought to hold)

| # | Company (ticker) | What it does | Value $bn | Sales growth 5y/yr | FCF margin | Op. margin | Shares/yr | FCF yield | Score /5 | Where to buy |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Booking Holdings (Booking.com) (BKNG) | World's largest online travel booker | 113.2 | 31.7% | 33.3% | 31.39% | -4.68% | 8.03% | 4.74 | US listing |
| 2 | Adobe (ADBE) | Creative and document software (fell 43% in 2026 on AI fears) | 77.5 | 13.1% | 37.9% | 36.75% | -2.69% | 12.71% | 4.4 | US listing |
| 3 | MercadoLibre (MELI) | Latin America's Amazon + payments + lending | 71.9 | 48.7% | 34.4% | 10.39% | 0.37% | 14.99% | 4.34 | US listing |
| 4 | Novo Nordisk (NVO) | Obesity and diabetes drugs (Wegovy, Ozempic) | 180.2 | 18.3% | 26.8% | 42.24% | –% | 5.15% | 4.33 | US listing |
| 5 | Hermès (RMS.PA) | Luxury leather goods with years-long waiting lists | 139.4 | 19.1% | 26.8% | 42.34% | 0.0% | 3.75% | 4.25 | Europe/other: check your broker (or a US OTC ADR) |
| 6 | Hong Kong Exchanges & Clearing (0388.HK) | Hong Kong's stock exchange operator | 58.6 | 7.0% | 76.8% | –% | 0.0% | 5.24% | 4.25 | offered by major Korean brokers |
| 7 | Intuit (INTU) | TurboTax, QuickBooks, Credit Karma | 72.1 | 19.7% | 31.7% | 25.67% | 0.76% | 8.49% | 4.23 | US listing |
| 8 | ASML (ASML) | Sole maker of EUV chip-printing machines | 485.2 | 17.4% | 26.0% | 34.92% | -1.51% | 2.68% | 4.2 | US listing |
| 9 | Lam Research (LRCX) | Chip etching and deposition machines | 224.6 | 12.9% | 28.3% | 32.32% | -1.94% | 2.41% | 4.2 | US listing |
| 10 | Airbnb (ABNB) | Home-sharing marketplace | 109.7 | 29.4% | 38.9% | 25.63% | –% | 4.2% | 4.16 | US listing |
| 11 | Mastercard (MA) | Card payment network | 577.4 | 16.5% | 49.8% | 58.86% | –% | 2.97% | 4.11 | US listing |
| 12 | KLA (KLAC) | Chip inspection machines | 177.4 | 15.9% | 31.1% | 38.21% | -2.82% | 2.11% | 4.1 | US listing |
| 13 | QUALCOMM (QCOM) | Phone and edge-AI chips, licensing | 163.9 | 13.5% | 28.4% | 28.59% | -1.09% | 7.82% | 4.1 | US listing |
| 14 | Deutsche Börse (DB1.DE) | Frankfurt exchange, clearing, index data | 61.0 | 12.2% | 43.4% | 38.71% | 0.0% | 5.3% | 4.1 | Europe/other: check your broker (or a US OTC ADR) |
| 15 | NetEase (NTES) | Chinese online games | 68.4 | 7.3% | 37.5% | 36.25% | -0.91% | 10.39% | 4.07 | US listing |
| 16 | Tencent (TCEHY) | WeChat, games, cloud (also 0700.HK) | 396.5 | 7.8% | 30.4% | 36.88% | -1.0% | 7.77% | 4.04 | US listing |
| 17 | ServiceNow (NOW) | Enterprise workflow software (fell 48% in 2026) | 83.1 | 24.1% | 31.9% | 17.03% | 1.03% | 5.51% | 3.98 | US listing |
| 18 | Arista Networks (ANET) | Data-centre network switches | 240.2 | 31.2% | 44.6% | 47.19% | 0.66% | 1.77% | 3.94 | US listing |
| 19 | Amphenol (APH) | Connectors and cables for AI servers | 182.3 | 21.8% | 16.7% | 25.84% | 0.33% | 2.4% | 3.93 | US listing |
| 20 | Ferrari (RACE) | Luxury sports cars, strict volume control | 70.2 | 14.6% | 23.4% | 28.88% | -1.14% | 3.12% | 3.93 | US listing |

Score = weighted 0–5 from the rules. FCF = free cash flow (cash left after investment). FCF yield = FCF ÷ market value (higher = cheaper). Shares/yr negative = buybacks. Data: companiesmarketcap.com, latest full year (2025 for most), grade B.

## The High-risk 20 (could multiply, could halve)

| # | Company (ticker) | What it does | Value $bn | Sales growth 5y/yr | Last year | FCF margin | Price swings (1-yr vol) | Risk score /5 | Where to buy |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Advantest (6857.T) | Chip testing machines (AI chips need far more testing) | 120.7 | 15.2% | 61.9% | 15.1% | 77.7% | 4.45 | offered by major Korean brokers |
| 2 | Reddit (RDDT) | Online communities; data licensing to AI firms | 18.1 | 46.3% | 69.2% | 23.9% | 76.7% | 4.41 | US listing |
| 3 | Robinhood (HOOD) | Retail trading app | 62.8 | 25.3% | 51.6% | 31.2% | 70.1% | 4.4 | US listing |
| 4 | SK Hynix (000660.KS) | High-bandwidth memory leader for AI chips | 672.7 | 18.1% | 49.8% | 11.7% | 94.7% | 4.4 | Korea |
| 5 | Monolithic Power Systems (MPWR) | Power chips for AI servers | 63.5 | 27.0% | 26.4% | 28.3% | 64.8% | 4.21 | US listing |
| 6 | Hanwha Aerospace (012450.KS) | Korean defence, engines, space | 27.9 | 30.5% | 142.4% | 8.7% | 66.2% | 4.21 | Korea |
| 7 | Datadog (DDOG) | Cloud monitoring software | 63.6 | 41.5% | 27.7% | 30.0% | 71.5% | 4.18 | US listing |
| 8 | Roblox (RBLX) | User-made games platform (still loss-making) | 50.0 | 26.3% | 35.8% | 16.8% | 76.0% | 4.13 | US listing |
| 9 | AMD (AMD) | AI GPUs and server CPUs, #2 to NVIDIA | 683.5 | 28.8% | 34.3% | 11.2% | 77.3% | 4.11 | US listing |
| 10 | Okta (OKTA) | Identity and login security | 34.4 | 34.8% | 15.3% | 18.2% | 71.9% | 4.04 | US listing |
| 11 | Vertiv Holdings (VRT) | Power and liquid cooling for data centres | 65.7 | 18.5% | 27.7% | 14.7% | 74.5% | 4.01 | US listing |
| 12 | Lasertec (6920.T) | Mask inspection tools for leading-edge chips | 20.6 | 26.9% | 5.0% | –% | 80.7% | 3.99 | offered by major Korean brokers |
| 13 | Zscaler (ZS) | Cloud security | 43.1 | 44.0% | 23.3% | 27.4% | 75.3% | 3.97 | US listing |
| 14 | Sea Limited (SE) | Shopee e-commerce, Garena games, SeaMoney (SE Asia) | 42.8 | 39.3% | 36.4% | 17.1% | 51.0% | 3.95 | US listing |
| 15 | AppLovin (APP) | Mobile ad-targeting software | 145.0 | 18.4% | 16.4% | 49.5% | 81.3% | 3.95 | US listing |
| 16 | Bloom Energy (BE) | Fuel-cell on-site power for data centres (not yet free-cash-flow positive) | 53.7 | 20.6% | 37.3% | -9.7% | 112.6% | 3.93 | US listing |
| 17 | Palantir (PLTR) | AI data software for governments and firms | 440.1 | 32.6% | 56.2% | 39.4% | 60.4% | 3.9 | US listing |
| 18 | Celestica (CLS) | Builds AI servers and network gear for hyperscalers | 25.3 | 16.6% | 28.5% | 3.6% | 82.8% | 3.88 | US listing |
| 19 | Foxconn Industrial Internet (601138.SS) | Foxconn unit assembling AI servers | 111.5 | 14.3% | 54.6% | 2.6% | 59.0% | 3.84 | offered by major Korean brokers |
| 20 | First Solar (FSLR) | US solar panel maker | 15.1 | 14.0% | 24.1% | -2.7% | 54.6% | 3.77 | US listing |

Price swings = annualised volatility of daily prices over the last year (Yahoo, to 10 Dec 2026). 70%+ means falls of half are normal. Several are loss-making or barely cash-positive (Roblox, Bloom Energy, First Solar on 3-year FCF); size these smallest.

Examples in each theme are companies from the screen; inclusion is not a buy signal. Grades as in `research/conclusions.md`.

## 15 themes to watch
1. **AI chips (accelerators)**: the processors that train and run AI. NVIDIA, AMD, Broadcom (custom chips).
2. **Chip making (foundries)**: who actually manufactures leading-edge chips. TSMC, Samsung.
3. **Chip equipment ("picks and shovels")**: the machines every chipmaker must buy. ASML, Applied Materials, Lam Research, KLA, Tokyo Electron.
4. **Memory and storage**: AI needs vast high-bandwidth memory; a boom-bust business (Micron and SK hynix are down ~⅓ since 1 Oct 2026, Yahoo, A). Micron, SK hynix, Samsung, SanDisk, Seagate.
5. **Data-centre power and cooling (the "building bit")**: transformers, switchgear, backup power, liquid cooling. Vertiv, Schneider Electric, Eaton, GE Vernova.
6. **Electricity generation and the grid**: data centres need 24-hour power; nuclear and gas plus grid upgrades. Constellation, Vistra, Siemens Energy, Hitachi.
7. **Construction and engineering for AI**: contractors that build data centres and grid lines. Quanta Services, EMCOR, Comfort Systems.
8. **Networking and optics**: moving data between chips and buildings. Arista, Broadcom, Cisco, Corning, Coherent.
9. **Cloud platforms**: renting out AI computing. Microsoft, Alphabet, Amazon, Oracle.
10. **AI software and data**: turning models into products companies pay for. Palantir, Snowflake, Datadog, ServiceNow (fell 48% in 2026 on AI-disruption fears, Yahoo, A).
11. **Cybersecurity**: AI raises the number and speed of attacks. CrowdStrike, Palo Alto Networks, Cloudflare, Zscaler.
12. **Robotics and physical AI**: robots in factories, warehouses and surgery. Intuitive Surgical, Keyence, Fanuc, ABB, Rockwell Automation, Tesla (Optimus).
13. **Space**: launch and satellite internet. SpaceX (IPO $135 in June 2026, now ≈ $138, EDGAR + Yahoo, A), Rocket Lab.
14. **Health innovation**: obesity drugs, gene editing, AI drug discovery. Eli Lilly, Novo Nordisk, Vertex.
15. **Payments and fintech**: digital money flows, including stablecoins. Visa, Mastercard, Nu Holdings, MercadoLibre.

## 10 ETFs
Fees are the issuers' published expense ratios as I know them; **not re-verified in this session** (grade C). Check the issuer page before buying.

| # | ETF | What it holds | Role | Watch out |
|---|---|---|---|---|
| 1 | **VT** Vanguard Total World (NYSE) | ≈ 9,500 stocks worldwide | Core: cheapest after Korean tax in my model (5.69% a year after tax on ₩200M over 10 yrs, `code/vehicle_compare.py`) | US-domiciled: US estate tax ≈ 27% of a $380k holding if you die while holding it (`code/us_estate_tax.py`) |
| 2 | **VWRA** Vanguard FTSE All-World UCITS Acc (London) | Same world market, Irish fund, reinvests dividends | Core alternative with no US estate-tax exposure (5.41% a year after tax in the same model) | Slightly higher fee; some Korean brokers don't offer London |
| 3 | **VOO** Vanguard S&P 500 | 500 largest US companies | US core | US only; US estate tax applies |
| 4 | **QQQM** Invesco Nasdaq-100 | 100 largest Nasdaq non-financials | Tech-heavy growth | Concentrated in a few megacaps |
| 5 | **SMH** VanEck Semiconductor | ≈ 25 largest chip firms | Theme 1–4 in one fund | Chip cycles: 40% falls are routine |
| 6 | **IEMG** iShares Core MSCI Emerging Markets | ≈ 2,500 emerging-market stocks | Diversify beyond US/Korea | Taiwan/China weight; political risk |
| 7 | **XLV** Health Care Select Sector SPDR | US healthcare leaders | Theme 14, steadier than tech | Drug-price politics |
| 8 | **BOTZ** Global X Robotics & AI | Robotics/automation makers worldwide | Theme 12 | Higher fee; small basket |
| 9 | **GRID** First Trust Smart Grid Infrastructure | Grid and electrification firms | Themes 5–7 | Higher fee; utilities rate-sensitive |
| 10 | **KODEX 200** (069500, KRX) | Korea's 200 largest | Won-priced; gains untaxed for small holders | Half is chips and Samsung group |

## What was checked, and what was not (read before buying)
- **Corrected this session, from filings and official data (grade A):**
  - NVIDIA's CEO Jensen Huang resigned on 11 Nov and was reinstated on 22 Nov 2026.
  - SpaceX trades about $138, **above** its $135 IPO price.
  - S&P 500: +3.2% this year (+4.4% with dividends).
  - Memory stocks: down about a third since 1 October.
  - Fed: the range has been 3.75–4.00% since 17 September; a 9 December hike is not yet confirmed.
- **Not done (paused to save your usage):**
  - deep dives from the companies' own filings for each pick;
  - an independent attack on each pick;
  - buy-price ranges;
  - the full 100,000-run simulation on real price history;
  - official-statute checks of the Korean tax rules.

  The lists are a **well-built shortlist, not a final verdict**. Before each purchase, read that company's latest annual report, or ask me to deep-dive it.
- **Market access** ("where to buy") is my reading of typical Korean broker menus, not verified with each broker (grade C).

## Questions for your parents and an adviser
1. Should the core be VT (US-listed: cheapest after tax, but exposed to US estate tax) or VWRA (Irish-listed: no US estate tax)?
2. Is a 60 / 30 / 10 split (index / strong / risky) right for a 10-year, untouched, won-spending goal?
3. How do I report the 22% overseas-gains tax each May, and should I sell gradually over several years to use the ₩2.5M yearly allowance more than once?
4. Do I need a W-8BEN form at my broker so US dividends are taxed at the 15% treaty rate?
5. Which of my brokers can buy Japan, Hong Kong, China A-shares and European listings, and at what fees and currency-exchange spreads?
6. If my parents add more money later, how does the 10-year gift-tax aggregation work?
