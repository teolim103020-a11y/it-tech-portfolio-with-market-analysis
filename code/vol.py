"""1-year annualised volatility of daily price changes (Yahoo, cached) for growth candidates. Output research/screen/vol.csv"""
import sys, os, csv, math
sys.path.insert(0, os.path.dirname(__file__))
from fetch import yahoo_series
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = list(csv.DictReader(open(os.path.join(ROOT, 'research/screen/scores.csv'))))
f = lambda x: float(x) if x not in ('', None, 'None') else None
cand = [x for x in R if ((f(x['g3']) or -99) >= 15 or (f(x['g1']) or -99) >= 25)]
EXTRA = ['MU', '000660.KS', 'AMD', 'NVDA', 'PLTR', 'RKLB', 'CRWV', 'TSLA', 'APP', 'NET', 'CRWD', 'SPCX', 'COIN', 'SNOW', 'VRT', 'CEG', 'VST', 'GEV', 'ARM', 'SMCI', 'IONQ', 'HOOD', 'SHOP', 'MELI', 'NU', 'AVGO', 'TSM', 'ASML', 'ANET', 'DELL', 'CLS', 'COHR', 'ALAB', 'CRDO']
tick = {x['ticker']: x['name'] for x in cand}
for t in EXTRA:
    tick.setdefault(t, t)
out = []
for t, n in tick.items():
    try:
        rows, m = yahoo_series(t, '1d', '1y')
    except Exception as e:
        out.append({'ticker': t, 'name': n, 'vol1y': '', 'ret1y': '', 'err': str(e)[:40]}); continue
    p = [r[2] for r in rows if r[2]]
    if len(p) < 120:
        out.append({'ticker': t, 'name': n, 'vol1y': '', 'ret1y': '', 'err': 'short history'}); continue
    rs = [math.log(b / a) for a, b in zip(p, p[1:]) if a > 0 and b > 0]
    mu = sum(rs) / len(rs)
    v = math.sqrt(sum((r - mu) ** 2 for r in rs) / (len(rs) - 1) * 252)
    out.append({'ticker': t, 'name': n, 'vol1y': round(v * 100, 1), 'ret1y': round((p[-1] / p[0] - 1) * 100, 1), 'err': ''})
with open(os.path.join(ROOT, 'research/screen/vol.csv'), 'w', newline='') as fh:
    w = csv.DictWriter(fh, ['ticker', 'name', 'vol1y', 'ret1y', 'err']); w.writeheader(); w.writerows(out)
print(len(out), 'errors', sum(1 for o in out if o['err']))
