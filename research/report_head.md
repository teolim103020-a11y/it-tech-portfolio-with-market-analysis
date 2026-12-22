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
