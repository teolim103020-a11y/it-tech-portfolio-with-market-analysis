# STATE: live checklist (update after every step)

Last updated: 2026-12-10 ~19:30 UTC. PAUSED at the user's request (running low on usage).
Resume rule: do the first unchecked item. Never re-fetch anything already cached in `data/`.

## FIRST
- [x] F1 Grade every earlier conclusion → `research/conclusions.md` (50 items: A 0, B 16, C 32, gaps 2)
- [x] F2 BRIEF.md saved; CLAUDE.md points to it; this STATE.md
- [x] F3 Asked 4 questions at once → `research/user_answers.md` (Korea-only resident; money already theirs, gift tax done; let evidence decide split; untouched 10+ yrs, spent in won)

## THEN
- [ ] T1 Re-check every B and C against filings/official data; correct or delete → `research/conclusions.md` status column
  - DONE (A, filings/official data): C01 KRW 1,317.46 on 4 Dec (FRED DEXKOUS); C02 10y 5.01% on 8 Dec, 2026 high 5.31% on 5 Oct (FRED DGS10) – "19-yr high" applies to Oct, not now; C03 Fed range 3.75–4.00% since 17 Sep 2026 per FRED; the 9 Dec hike is NOT yet in FRED – unverified; C08 S&P 500 7,067.66 on 10 Dec, +3.2% price / +4.4% TR YTD (was +6.0/+7.2: corrected); C10 KOSPI 5,260.88 on 9 Dec, +24.8% YTD; C11 Samsung ₩182,400 (9 Dec), +52% YTD; C12 SK hynix ₩1,229,000 (9 Dec), +89% YTD; C13 memory stocks −33–34% since 1 Oct (MU, Samsung, SKH); SKH −58% from June peak; C43 MU +152%, DELL +165%, AMD +92%, NVDA −32%, NOW −48%, ADBE −43%, NET +70%, ORCL −50%, CRWV −38% (Yahoo, `research/recheck/market_raw.txt`).
  - DONE by agent (`research/recheck/filings_A.md`): C16 WRONG – Huang resigned 11 Nov, reinstated CEO 22 Nov (8-K 23 Nov); C17 CONFIRMED Q3 FY27 revenue $115.844bn (+103%); C18 trailing P/E 13.6× at $126.27, mcap ≈ $3.03tn; C20 IPO $83 on 19 Nov = ≈ $1.10tn, ≈ $1.5tn now at ~$116; C21 Amazon 14.6%, Google 13.4% (non-voting Class N); C23 SpaceX IPO $135 (June), now ≈ $137.9, ≈ $1.87tn; 9M-2026 revenue $27.08bn vs $13.71bn.
  - NOT DONE (agents stopped at user's request; rerun): filings B (C15, C22, C24–C28), secondary claims (C04–C07, C09, C14, C19, C35–C39), tax claims (C29–C33, C49, C50 + full TAX.md). Check whether partial files exist in research/recheck/ and research/tax/ first.
- [ ] T2a Scoring rules → `research/scoring_rules.md`
- [ ] T2b Screen 300+ companies worldwide → `research/screen/universe.csv`, `research/screen/scores.csv`
  - Universe built: `research/screen/universe_all.csv` (top 2,000 worldwide, sector-tagged; `code/universe.py`). Screen set = 722 companies (top 500 minus 112 banks/insurers/REITs/asset managers, plus 330 growth-sector firms ≥ $15bn). Fundamentals fetch (`code/fundamentals.py`, stage 1 revenue+FCF, stage 2 margin/debt/cash/shares) was running in the background into `research/screen/fund_raw.json`; on resume rerun `python3 code/fundamentals.py 1` then `2` (cached pages are skipped).
- [ ] T2c Cut to 25, log every drop with a reason → `research/screen/drops.md`, `research/screen/finalists.md`
- [ ] T3 25 deep dives (10y sales, margins, FCF, shares; implied growth; bear/base/bull with probabilities; case against; 3 sell triggers) → `research/deep/<TICKER>.md` (0/25)
- [ ] T4 25 fresh-agent attacks rebuilding 5 key numbers from source; fix or drop → `research/attack/<TICKER>.md` (0/25)
- [ ] T5 Portfolio tests: index alone, fund+picks, picks alone, 3–5 favourites; real history; 100k+ sims; 10/20/30y; KRW; after costs and tax; one-at-a-time buying; no skill; assumption stress → `code/sim.py`, `research/sim_results.md`
- [ ] T6 Tax and ownership from official sources (Korean gift tax, Korean overseas-share tax, UK tax, US estate tax) + adviser questions → `research/tax/TAX.md`
- [ ] T7 REPORT.md (≤10 pages, answer first)
- [ ] T8 Fresh-agent review rounds until two consecutive rounds find nothing material → `research/reviews/round<N>.md`
- [ ] T9 Strengthen the lowest-graded remaining conclusions
- [ ] T10 Back up working files to a private artifact (durability) and print the final checklist with counts

## Notes / decisions log
- 2026-12-10: User added: any listed stock worldwide is eligible (recorded in research/user_answers.md).
- 2026-12-10: Yahoo needs User-Agent 'Mozilla/5.0' exactly (a full browser string gets HTTP 429); FRED needs a plain client name; fetch.py handles both and throttles across processes.
- 2026-12-10: Tax agent was stopped mid-way but left outputs in research/tax/ (gift_tax_output.txt, us_estate_tax_output.txt, vehicle_compare_output.*) and scripts in code/ — review before rerunning; TAX.md not yet written.
- 2026-12-10: PAUSED by user ("running out"). Next on resume: rerun the three stopped agents (filings B, secondary, tax), finish T2b, then T2a scoring rules.
- 2026-12-10: Network: added 12 hosts to the Default environment (user approved). www.nts.go.kr does not connect; using law.go.kr.
- 2026-12-10: SEC needs a declared User-Agent; using a generic one (see CLAUDE.md).

## 11 Dec 2026: user narrowed the goal (moderate usage)
New ask: 10 ETFs, 20 strong companies, 20 high-risk/high-upside companies, 15 themes. DONE → `REPORT.md`.
- [x] Scoring rules → `research/scoring_rules.md`
- [x] Screen of 722 companies (top 500 + growth firms ≥$15bn) → `research/screen/scores.csv` (`code/score.py`; data companiesmarketcap, grade B)
- [x] Lists + 685 logged drops → `research/screen/lists.csv`, `research/screen/drops.csv` (`code/lists.py`, `code/vol.py`)
- [x] 15 themes + 10 ETFs → `research/categories_etfs.md`
- [x] REPORT.md assembled (`code/report_tables.py`)
Still open from the original brief (only if the user asks): per-company deep dives and attacks, price ranges, 100k-run real-history simulation, statute-level tax checks.
