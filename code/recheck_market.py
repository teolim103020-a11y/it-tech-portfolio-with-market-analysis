"""T1 re-check of market-data claims C08, C10-C13, C43 from Yahoo daily closes (cached)."""
import sys; sys.path.insert(0, '.')
from fetch import yahoo_series, meta
SYMS = ['^GSPC', '^SP500TR', '^KS11', '005930.KS', '000660.KS', 'MU', 'DELL', 'AMD', 'NVDA', 'NOW', 'ADBE', 'NET', 'ORCL', 'CRWV', 'ANT', 'SPCX']
out = {}
for s in SYMS:
    try:
        rows, m = yahoo_series(s, '1d', '1y')
    except Exception as e:
        print(s, 'ERR', e); continue
    base = [r for r in rows if r[0] <= '2025-12-31']
    last = rows[-1]
    ytd = (last[1] / base[-1][1] - 1) * 100 if base else None
    out[s] = (last, base[-1] if base else None, ytd, m.get('currency'))
    print(f"{s:10s} last {last[0]} close {last[1]:.2f} {m.get('currency')}  | 2025-end {base[-1][0] if base else '-'} {base[-1][1] if base else '-'} | YTD price {ytd:+.1f}%" if base else f"{s:10s} last {last[0]} {last[1]:.2f} (listed in 2026; first {rows[0][0]} {rows[0][1]:.2f})")
# memory value change since 1 Oct 2026 (C13): price change x shares (shares from SEC/DART later); here: price moves only
for s in ['MU', '005930.KS', '000660.KS']:
    rows, m = yahoo_series(s, '1d', '1y')
    oct = [r for r in rows if r[0] <= '2026-10-01'][-1]
    pk = max(rows, key=lambda r: r[1])
    print(s, 'since 1 Oct', oct[0], f'{(rows[-1][1]/oct[1]-1)*100:+.1f}%', '| 2026 peak', pk[0], round(pk[1], 2), f'now vs peak {(rows[-1][1]/pk[1]-1)*100:+.1f}%')
print('source example:', meta('prices/_GSPC_1d_1y.json'))
