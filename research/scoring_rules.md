# Scoring rules (step T2a), written before scoring

Data: annual figures in USD from companiesmarketcap.com (grade B; fetched 10 Dec 2026; cached in `data/misc/cmc/co/`), market values from the same site's ranking (10 Dec 2026). Code: `code/score.py`. Output: `research/screen/scores.csv`.

Gate (before scoring): market value ≥ $15bn (top-500 names any size); at least 4 years of revenue; not a bank, insurer, REIT, property company or asset manager (balance-sheet businesses that these cash-flow and debt rules do not measure; the index fund already owns them). Anthropic is excluded for conflict of interest (Claude is made by Anthropic).

Each factor scores 0–5; total = weighted average (0–5).

| Factor | Weight | Measure | 5 | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|---|---|
| Room to grow | 25% | revenue CAGR over the last 5 years (blend 70%) and last year's growth (30%) | ≥25% | 15–25 | 10–15 | 5–10 | 0–5 | <0 |
| Cash flow | 20% | free-cash-flow margin, average of last 3 years | ≥25% | 15–25 | 8–15 | 3–8 | 0–3 | <0 |
| Debt | 10% | (debt − cash) ÷ latest FCF, in years | net cash | <1 | 1–2 | 2–4 | 4–6 | >6 or FCF ≤ 0 with debt |
| Competitive edge | 20% | latest operating margin (60%) and its stability: 5-yr range of operating margin (40%) | ≥30% / range <8pp | 20–30 / <15 | 12–20 / <25 | 6–12 / <40 | 0–6 / <60 | <0 / ≥60 |
| Share dilution | 10% | change in shares outstanding a year over 5 years | ≤−2% | −2 to −0.5 | −0.5 to +0.5 | +0.5 to +2 | +2 to +4 | >+4 |
| Price | 15% | free-cash-flow yield (latest FCF ÷ market value) | ≥6% | 4–6 | 3–4 | 2–3 | 1–2 | <1 or FCF ≤ 0 |

Lists built from the scores (then checked by hand for obvious data errors, each correction logged):
- **Strong 20**: highest total score among companies ≥ $50bn with FCF positive in each of the last 3 years; at most 4 from one sector.
- **High-risk, high-upside 20**: highest "upside" score = room to grow ×0.5 + competitive edge ×0.2 + price ×0.1 + (5 − size score) ×0.2, where size score rewards being smaller (≥$1tn = 5 … <$40bn = 0), among companies with revenue growth ≥15% a year over 3 years or last year ≥25%; not in the Strong 20; at most 5 from one sector.

What the scores cannot see: moats that don't yet show in margins, management, regulation, geopolitics, and valuations of businesses with no free cash flow yet. Those are judged in the write-up and flagged.
