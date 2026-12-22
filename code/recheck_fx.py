"""C39: USD/KRW monthly volatility and correlation with USD world-equity returns.
Sign convention: dFX = month-end USDKRW % change; positive = KRW weakens (more won per dollar).
Sources: FRED DEXKOUS (https://fred.stlouisfed.org/series/DEXKOUS), Yahoo ACWI and ^GSPC adjusted close (monthly, USD).
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fetch import *

def month_end(daily):
    d = {}
    for dt, v in daily:
        d[dt[:7]] = (dt, v)   # last obs of each month
    return {k: v[1] for k, v in d.items()}, {k: v[0] for k, v in d.items()}

def rets(m):
    ks = sorted(m)
    return {ks[i]: m[ks[i]] / m[ks[i-1]] - 1 for i in range(1, len(ks))}

def sd(x):
    mu = sum(x)/len(x); return math.sqrt(sum((a-mu)**2 for a in x)/(len(x)-1))

def corr(a, b):
    ma, mb = sum(a)/len(a), sum(b)/len(b)
    c = sum((x-ma)*(y-mb) for x, y in zip(a, b))
    return c / math.sqrt(sum((x-ma)**2 for x in a) * sum((y-mb)**2 for y in b))

fx_m, fx_d = month_end(fred('DEXKOUS'))
last_fx = max(fx_m)
print('DEXKOUS last month-end obs:', max(fx_d.values()), 'months', len(fx_m))
fxr = rets(fx_m)

def ym(d): return d[:7]
def yahoo_m(sym):
    # NB: range=max returns quarterly bars for ^GSPC, so use an explicit 27y range (monthly bars)
    s, meta = yahoo_series(sym, '1mo', '27y' if sym == '^GSPC' else 'max')
    m = {}
    for d, c, a in s:
        m[ym(d)] = a   # monthly bars stamped at month start (last bar may be partial month)
    return m

def vol(start, end='2026-12'):
    # exclude incomplete current month
    ks = [k for k in sorted(fxr) if start <= k <= end]
    x = [fxr[k] for k in ks]
    return len(x), sd(x), sd(x)*math.sqrt(12), ks[0], ks[-1]

# last complete month = November 2026 (today 10 Dec 2026)
END = '2026-11'
for st in ('2000-01', '2010-01'):
    n, s, a, k0, k1 = vol(st, END)
    print(f'USDKRW vol from {k0} to {k1}: n={n} monthly sd={s*100:.2f}% annualised={a*100:.2f}%')

for sym, st in (('ACWI', '2008-04'), ('^GSPC', '2000-01')):
    eq = rets(yahoo_m(sym))
    ks = [k for k in sorted(eq) if k in fxr and st <= k <= END]
    # also drop months where Yahoo bar is month-start dated; both keyed on YYYY-MM so aligned
    a = [fxr[k] for k in ks]; b = [eq[k] for k in ks]
    print(f'{sym}: {ks[0]}..{ks[-1]} n={len(ks)} corr(dUSDKRW, USD equity ret)={corr(a,b):.3f}; equity ann vol={sd(b)*math.sqrt(12)*100:.1f}%')
    for st2 in ('2010-01',):
        kk = [k for k in ks if k >= st2]
        print(f'   from {st2}: n={len(kk)} corr={corr([fxr[k] for k in kk],[eq[k] for k in kk]):.3f}')

# Notes: ^GSPC adjclose is a PRICE index (no dividends); ACWI adjclose is total return in USD. Current month (Dec 2026) excluded as incomplete.
