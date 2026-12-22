# Filings recheck A (prepared 10 Dec 2026)
All arithmetic: /home/user/portfolio/code/recheck_filings_A.py (output saved in filings_A_script_output.txt). Prices are Yahoo query2 daily closes cached in /home/user/portfolio/data/prices/*_q2.json; the 10 Dec 2026 point is the live/intraday price at fetch time (query1 returned HTTP 429, another process shares the IP).

## C16 NVIDIA CEO
- VERDICT: WRONG / OUTDATED. Huang resigned (accepted 11 Nov 2026, announced 12 Nov), but he was REINSTATED as President and CEO on 22 Nov 2026 (press release 23 Nov). CEO now: Jensen (Jen-Hsun) Huang. Kress was interim CEO only 11-22 Nov 2026 and remains CFO.
- Detail: 8-K 0001045810-26-000082 (filed 2026-11-12): Board accepted resignation of Huang as President, CEO and director effective immediately 11 Nov; Colette Kress (CFO, 59) interim CEO; Harvey C. Jones named Chair. 8-K 0001045810-26-000090 (filed 2026-11-23): Board reinstated Huang effective immediately 22 Nov; Ex 99.1 says unanimous vote, Board "received input from senior levels of the United States government". 8-K 0001045810-26-000100 (filed 2026-12-09, event 7 Dec): Huang "resigned on November 11, 2026 due to his violations of the Company's Code of Conduct and Conflict of Interest Policy", forfeited unvested equity worth about $189m; after reinstatement his salary cut to $1, no cash incentive and no new equity through FY2028. Kress got a $250,000 stipend and $20m RSU grant for the interim period.
- Grade A. Sources: https://www.sec.gov/Archives/edgar/data/1045810/000104581026000082/nvda-20261111.htm (+ Ex 99.1 nvidiaannouncesceotransiti.htm); .../000104581026000090/nvda-20261122.htm (+ nov23pressrelease.htm); .../000104581026000100/nvda-20261207.htm
- Quote: "reinstated Jen-Hsun Huang as NVIDIA's President, Chief Executive Officer and member of the Board of Directors, effective immediately." (8-K 23 Nov 2026)

## C17 NVIDIA Q3 FY27 revenue
- VERDICT: CONFIRMED. Quarter ended 25 Oct 2026 revenue $115,844m (115.8bn); same quarter prior year (ended 26 Oct 2025) $57,006m; growth +103.2% (company says +103%, +20% sequentially; Data Center $107.6bn, +110%). 9M FY27 $293,681m vs $147,811m.
- Grade A. Source: 10-Q filed 2026-12-09 acc 0001045810-26-000101 https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm and XBRL companyfacts (Revenues).
- Quote: "Revenue was $115.8 billion, up 103% from a year ago and up 20% sequentially."

## C18 NVIDIA valuation (trailing, not forward)
- VERDICT: UNVERIFIED as stated (forward P/E needs consensus, not in filings). Trailing P/E computed: 13.6x. A forward P/E of 9-14 is not inconsistent in direction but is unsupported here.
- Diluted EPS (XBRL EarningsPerShareDiluted): Q4 FY26 = 4.90 (FY) - 3.14 (9M) = 1.76; Q1 FY27 2.39; Q2 2.46; Q3 2.70; sum 9.31. Last price $126.27 (Yahoo, 2026-12-10) / 9.31 = 13.56x. (6-month closing high 239.24, so the price has fallen sharply; 5 Dec-10 Dec move 156.67 to 126.27.)
- Shares: cover of 10-Q: 24.0 billion outstanding at 7 Dec 2026 (rounded to 0.1bn in filing); Q3 diluted weighted average 24,186m. Market cap = 126.27 x 24.0bn = about $3.03tn (3.05tn using 24.186bn).
- Grade A (filing + Yahoo). Source as C17.
- Quote: "The number of shares of common stock, $0.001 par value, outstanding as of December 7, 2026, was 24.0 billion."

## C20 Anthropic IPO
- VERDICT: PARTLY. $83.00 per share CONFIRMED; listing 19 Nov 2026 as ANT (Nasdaq) per 424B4 (settlement about 20 Nov). Valuation of about $1.5tn is WRONG at the IPO price: all classes after offering = 13,219,642,276 shares x $83 = about $1.10tn ($1,097bn); Class A only = 7,583,103,996 x $83 = $629bn. $1.5tn is roughly the CURRENT value: last close $116.23 (2026-12-10) x 13.22bn = about $1.54tn (Class A only $881bn). Basic shares only; excludes 1.77bn options, 1.03bn RSUs and further convertible-note shares (Amazon cap), so a fully diluted figure would be higher.
- Offering: 956,351,354 Class A sold by company + 23,648,646 by selling stockholders = 980,000,000 shares, gross $81.34bn; underwriters' option 147,000,000 more. Plus concurrent private placement $26.0bn of Class N (313,253,007 shares): Google $10.0bn, NVIDIA $10.0bn, AMD $2.5bn, Broadcom, Micron, Microsoft $1.0bn each, TSMC $0.5bn. Shares after offering: Class A 7,583,103,996; Class N 5,636,538,278; Class T 1; Class F 1; total 13,219,642,276 (13,366,642,276 if option exercised). Price path: first close 97.17 (19 Nov), low 81.91, high 126.00 (4 Dec).
- Grade A. Source: 424B4 filed 2026-11-19 acc 0001628280-26-074944 https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm
- Quote: "The initial public offering price per share is $83.00. We have been approved to list our Class A common stock on the Nasdaq Global Select Market under the symbol 'ANT.'"

## C21 Alphabet / Amazon ownership
- VERDICT: CORRECTED (close). After the offering and private placement: Amazon 1,936,452,353 Class N shares = 14.6% of outstanding capital stock (34.4% of Class N); Google 1,774,959,745 Class N = 13.4% of capital stock (31.5% of Class N). Claim said 13.7% / 14.7%. My own ratio on the 13.22bn total: Amazon 14.65%, Google 13.43%. Both stakes are non-voting Class N. If Amazon's notes ($6.2bn) converted without its ownership cap, Amazon would hold 48.5% of Class N / 23.6% of capital stock (Amazon has not waived the cap). Cap = 12% of capitalization.
- Other 5%+: the beneficial-ownership table (voting classes only) lists no one above 5% except the Long-Term Benefit Trust (the single Class T share, 100%) and the Founder LLC (the single Class F share, 50.1% of votes). Dario Amodei about 3.1% of Class A after offering, Daniela Amodei 3.1%, directors/officers as a group 6.4% of Class A. Amazon and Google do not appear in that table because Class N is non-voting.
- Material relationships (for conflict-of-interest disclosure), all from the 424B4:
  - Google/Alphabet: shareholder; $10.0bn Class N purchase in the private placement; "Google 2026 NPA" convertible facility $20.0bn reduced to $10.0bn by that purchase; CSP hosting agreement (Mar 2026, amended) with commitment to spend at least about $121.3bn Apr 2026 - Jul 2033; further TPU compute of about $125-150bn estimated; Claude sold on Google Cloud, Anthropic pays a fee to the CSP.
  - Amazon: shareholder; convertible notes $6.2bn outstanding (Amazon 2023/2024 NPA, held through AWS); Amazon 2026 NPA facility $15.0bn undrawn; April 2026 agreement to spend at least $110.0bn May 2026 - Apr 2036; Trainium compute; Claude sold on AWS (Bedrock).
  - Microsoft: $1.0bn Class N purchase in private placement; agreement of Nov 2025 (amended) to spend $47.2-49.2bn Nov 2026 - Jun 2033; Claude on Azure/Microsoft Foundry.
  - NVIDIA: $10.0bn Class N purchase in private placement; "strategic partnership" for GPU compute and joint design work (no dollar commitment found in the document); Anthropic also buys NVIDIA-GPU compute indirectly (SpaceXAI up to $120.5bn, Nscale about $44.6bn, Microsoft).
  - Revenue sharing: Anthropic contracts directly with customers and "pays a fee" to each CSP; fee amounts not stated in the passages I read. UNVERIFIED for amount.
  - Total committed compute/lease spend about $900.9bn as of/after 30 Sep 2026.
- Grade A. Source: same 424B4. Page references: summary "Certain stockholders"; "Principal and Selling Stockholders" p.298-300; MD&A compute commitments p.179; convertible notes p.172-174.
- Quote: "Amazon and Google LLC will hold 1,936,452,353 and 1,774,959,745 shares of our Class N common stock... 14.6% and 13.4% of our outstanding capital stock"

## C23 SpaceX
- VERDICT: PARTLY / WRONG on current price. IPO price $135.00 CONFIRMED (424B4 filed 2026-06-12, prospectus dated 11 Jun 2026, delivery about 15 Jun; trading began 12 Jun 2026 per Yahoo, first close $160.95). Nasdaq/Nasdaq Texas, symbol SPCX. 555,555,555 Class A shares sold, gross $75.0bn. After offering: Class A 7,380,196,910 + Class B 5,695,668,265 = 13,075,865,175 shares, about $1.77tn at $135.
- Current: last close $137.89 (Yahoo, 2026-12-10), NOT $114-129. Last 22 sessions range $125.81-143.50; 6-month low $108.27, high $211.39. Shares per 10-Q cover (15 Oct 2026): Class A 8,246,541,218 + Class B 5,334,522,491 = 13,581,063,709. Market value = 137.89 x 13.581bn = about $1.87tn (not $1.5tn). Class A and B valued at the same price (B unlisted, 10 votes-style control by Musk, includes restricted performance shares).
- 10-Q (quarter ended 30 Sep 2026, filed 2026-10-22, $ millions): 9M revenue $27,083 vs $13,714 prior year (+97.5%); 9M income from operations $705 vs loss $(1,216); Q3 revenue $14,575 vs $5,576; Q3 operating income $2,791 vs $(273). SI (AI) revenue 9M $10,939 vs $2,278 (reflects xAI merger).
- Grade A. Sources: https://www.sec.gov/Archives/edgar/data/1181412/000162828026042639/spaceexplorationtechnologi.htm ; https://www.sec.gov/Archives/edgar/data/1181412/000162828026066880/spcx-20260930.htm
- Quote: "Initial public offering price ... $ 135.00 $ 74,999,999,925" (424B4 cover); "As of October 15, 2026, the registrant had 8,246,541,218 shares of Class A common stock and 5,334,522,491 shares of Class B"

## Notes
- Anthropic is the researcher's maker: ANT and the NVIDIA/Alphabet/Amazon/Microsoft links are a conflict of interest; flag them wherever these companies are judged.
- Yahoo closes for 10 Dec 2026 may be intraday; refresh before publishing.
