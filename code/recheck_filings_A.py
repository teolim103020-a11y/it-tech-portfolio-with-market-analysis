"""Recheck of NVDA / ANT / SPCX claims from SEC filings and Yahoo. Run: python3 -I recheck_filings_A.py"""
import os, sys, json, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fetch import *

def px(sym, rng='6mo'):
    """Yahoo daily closes via query2 (query1 returned HTTP 429), cached by fetch.cached."""
    url = f'https://query2.finance.yahoo.com/v8/finance/chart/{sym}?range={rng}&interval=1d&events=div%2Csplits&includeAdjustedClose=true'
    j = json.loads(cached(f'prices/{sym}_1d_{rng}_q2.json', url, WEB_UA, 0.4))
    r = j['chart']['result'][0]
    rows = [(datetime.datetime.utcfromtimestamp(t).strftime('%Y-%m-%d'), c) for t, c in zip(r['timestamp'], r['indicators']['quote'][0]['close']) if c]
    return rows, r['meta']

# ---- Item 2: NVDA Q3 FY27 revenue (XBRL, 10-Q acc 0001045810-26-000101)
q3_27, q3_26 = 115844e6, 57006e6
print('NVDA Q3 FY27 rev', q3_27, 'Q3 FY26', q3_26, 'growth %.1f%%' % ((q3_27/q3_26-1)*100))

# ---- Item 3: trailing EPS and P/E
q4_26 = 4.90 - 3.14           # FY26 diluted EPS 4.90 minus 9M FY26 3.14
eps = [q4_26, 2.39, 2.46, 2.70]  # Q4 FY26, Q1, Q2, Q3 FY27 (10-Q / 10-K XBRL EarningsPerShareDiluted)
ttm = sum(eps)
rows, meta = px('NVDA')
p = rows[-1]
sh = 24.0e9  # dei:EntityCommonStockSharesOutstanding, 10-Q cover, 2026-12-07 (rounded to 0.1bn in filing)
print('NVDA EPS quarters', [round(e, 2) for e in eps], 'TTM', round(ttm, 2))
print('NVDA last close', p, 'PE', round(p[1]/ttm, 2), 'mktcap $tn', round(p[1]*sh/1e12, 3))
print('NVDA Q3 diluted shares 24.186bn -> mktcap at that count $tn', round(p[1]*24.186e9/1e12, 3))
print('NVDA TTM net income-based check: Q4 FY26 NI=', 120067-77107, 'm')

# ---- Item 4: ANT
ipo = 83.0
total_after = 13_219_642_276   # Class A+N+T+E+F after offering and private placement (424B4 p.21)
a_after, n_after = 7_583_103_996, 5_636_538_278
print('ANT total', total_after, 'sum check', a_after+n_after+1+1, 'mktcap@83 $bn', round(total_after*ipo/1e9, 1))
print('ANT 424B4 shares sold by co', 956_351_354, 'selling holders', 23_648_646, 'total', 956_351_354+23_648_646, 'gross', (956_351_354+23_648_646)*ipo/1e9)
print('ANT Class A only @83 $bn', round(a_after*ipo/1e9, 1))
try:
    ra, ma = px('ANT')
    pa = ra[-1]; print('ANT last', pa, 'first', ra[0], 'mktcap all classes $bn', round(total_after*pa[1]/1e9, 1), 'Class A only $bn', round(a_after*pa[1]/1e9, 1))
except Exception as e:
    print('ANT yahoo', e)
# ownership
for n, s in [('Amazon', 1_936_452_353), ('Google', 1_774_959_745)]:
    print(n, 'Class N pct', round(s/n_after*100, 1), 'of total', round(s/total_after*100, 2))

# ---- Item 6: SPCX
ipo_s = 135.0
A, B = 7_380_196_910, 5_695_668_265
print('SPCX after IPO shares', A+B, 'mktcap@135 $tn', round((A+B)*ipo_s/1e12, 3))
Aq, Bq = 8_246_541_218, 5_334_522_491   # 10-Q cover as of 2026-10-15
print('SPCX 10-Q cover shares', Aq+Bq)
try:
    rs, ms = px('SPCX')
    ps = rs[-1]; print('SPCX last', ps, 'first', rs[0], 'mktcap $tn', round((Aq+Bq)*ps[1]/1e12, 3))
except Exception as e:
    print('SPCX yahoo', e)
print('SPCX 9M rev 27083 vs 13714 growth %.1f%%' % ((27083/13714-1)*100), 'op inc 705 vs -1216 ($m)')

# ---- extra: price ranges
for s in ['NVDA', 'ANT', 'SPCX']:
    r, m = px(s)
    last30 = [c for d, c in r[-22:]]
    print(s, 'since', r[0][0], 'min %.2f max %.2f' % (min(c for d, c in r), max(c for d, c in r)), '| last ~22 sessions min %.2f max %.2f' % (min(last30), max(last30)))
    print('   closes', [(d, round(c, 2)) for d, c in r[-8:]])
