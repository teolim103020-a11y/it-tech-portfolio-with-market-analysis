# Investment research project

Read these first, in this order:
1. `BRIEF.md`: the user's goal and rules, verbatim. It overrides anything else here.
2. `STATE.md`: the live checklist. Resume from the first open item, and update it after every step.
3. `research/conclusions.md`: every conclusion with its evidence grade (A filing, B good secondary, C weak or unchecked).

## Conventions
- Every number carries a source URL and the date it was fetched or published. Unverifiable numbers say so; never invent one.
- All maths in code under `code/`, outputs under `research/` or `data/`. Raw downloads are cached in `data/` and never re-fetched (check the cache first).
- SEC requests need the header `User-Agent: PersonalResearch research@example.com` (a generic contact, never the user's details).
- Allowed hosts this environment adds: data.sec.gov, www.sec.gov, query1/query2.finance.yahoo.com, fred.stlouisfed.org, mba.tuck.dartmouth.edu, companiesmarketcap.com, dart.fss.or.kr, www.law.go.kr, www.irs.gov, www.gov.uk. www.nts.go.kr does not connect; use law.go.kr for Korean statutes.
- Research only: no broker logins, no trades, no personal details in any request.
- Conflict of interest: the researcher is Claude, made by Anthropic. Anthropic listed in Nov 2026 (to verify) and has commercial ties to Alphabet, Amazon, Microsoft and NVIDIA (to verify); flag wherever these companies are judged.
- The old interactive page is `site/index.html` (artifact slug 76741a25-5462-445c-b78f-0f363f7b5146). Its numbers are superseded by this research.
