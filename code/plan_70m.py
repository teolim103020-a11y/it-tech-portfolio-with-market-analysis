"""Rescale the plan to 70M won: position sizes, what one share/lot costs, tax at this size.
Prices: cached Yahoo closes (10 Dec 2026). FX: Yahoo cross rates where cached, else the FRED won rate.
Lot sizes (100 shares in Tokyo, Shanghai, HKEX for 0388) are exchange conventions, not fetched: grade C.
Run: python3 code/plan_70m.py"""
import csv, os, sys, contextlib, io, copy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fetch import yahoo_series, ROOT
from us_estate_tax import nra_estate_tax, usdkrw
from gift_tax import gift_tax
import vehicle_compare as vc
M = 1_000_000
TOTAL = 70 * M
fx_d, fx = usdkrw()
print(f'USD/KRW {fx} ({fx_d}, FRED)')
core, strong, risky = .6 * TOTAL, .3 * TOTAL, .1 * TOTAL
print(f'core {core/M:.1f}M | strong {strong/M:.1f}M = 10 x {strong/10/M:.2f}M | risky {risky/M:.1f}M = 5 x {risky/5/M:.2f}M')
print(f'caps: 5% {TOTAL*.05/M:.2f}M, 10% {TOTAL*.10/M:.2f}M, 25% {TOTAL*.25/M:.2f}M')
CUR = {}
def won_rate(c):
    if c == 'KRW': return 1.0
    if c == 'USD': return fx
    if c not in CUR:
        s, _ = yahoo_series(f'{c}=X', '1d', '1mo')   # units of c per USD
        CUR[c] = fx / s[-1][1]
    return CUR[c]
LOT = {'.T': 100, '.SS': 100, '.HK': 100}
print('\nlist    ticker      price            date        lot  min buy (won)  target   fits?')
for r in csv.DictReader(open(os.path.join(ROOT, 'research/screen/lists.csv'))):
    if r['list'] not in ('strong', 'risky'): continue
    t = r['ticker']; tgt = strong/10 if r['list'] == 'strong' else risky/5
    s, m = yahoo_series(t, '1d', '1y')
    lot = next((v for k, v in LOT.items() if t.endswith(k)), 1)
    cost = s[-1][1] * won_rate(m['currency']) * lot
    print(f"{r['list']:7s} {t:10s} {s[-1][1]:>12,.2f} {m['currency']} {s[-1][0]} {lot:4d} {cost:14,.0f} {tgt/M:6.1f}M  {'yes' if cost<=tgt else 'NO'}")
print('\nUS estate tax: ')
print(f'  70M won = ${TOTAL/fx:,.0f}; $60,000 threshold = {60000*fx/M:.1f}M won; tax now ${nra_estate_tax(TOTAL/fx):,.0f}')
for mult in (1.5, 1.967, 3): print(f'  if it grows to {mult}x, all US-situs: ${TOTAL*mult/fx:,.0f} -> tax ${nra_estate_tax(TOTAL*mult/fx):,.0f}')
print('\nGift tax on 70M from a parent, no earlier gifts in 10 yrs:')
for l, kw in (('adult', {}), ('minor', dict(deduction_limit=20*M, minor=True))):
    print(' ', l, f"{gift_tax(TOTAL, **kw)['payable']/M:.2f}M")
a = 500*M; pt = gift_tax(a)['computed']
print(f"  adult, if the same parents already gave 500M in the last 10 yrs: {gift_tax(TOTAL, prior_gifts_10y=a, prior_tax_computed=pt)['payable']/M:.2f}M")
print('\nFund type for the core (42M won, 7%/yr assumed, 10 yrs, after Korean tax):')
p = copy.deepcopy(vc.P); p['P0'] = core
for v in ('VT', 'IRL', 'KR'):
    o = vc.run(v, p); print(f"  {v:4s} {o['after_tax_value']/M:.1f}M  {o['after_tax_cagr']:.2%}/yr")
print('\nOld simulation (500M, grade C) as multiples, rescaled:')
for l, x in (('index only', 876/500), ('old index+17 stocks mix', 834/500)): print(f'  {l}: {x:.2f}x -> {x*TOTAL/M:.0f}M')
