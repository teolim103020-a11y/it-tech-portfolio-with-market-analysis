"""Score the screen set per research/scoring_rules.md. Input: research/screen/fund_raw.json + universe_all.csv. Output: research/screen/scores.csv"""
import json, csv, os, math, statistics as st
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
U = {r['slug']: r for r in csv.DictReader(open(os.path.join(ROOT, 'research/screen/universe_all.csv')))}
F = json.load(open(os.path.join(ROOT, 'research/screen/fund_raw.json')))
EXCL = {'anthropic': 'conflict of interest (Claude is made by Anthropic)', 'interactive-brokers': 'broker: balance-sheet business the cash-flow rules cannot measure', 'christian-dior': 'holding company for LVMH (duplicate)'}
FIN = {'banks', 'insurance', 'reit', 'real-estate', 'asset-management', 'investment'}


def band(x, cuts, rev=False):
    """cuts: thresholds for scores 5,4,3,2,1 (descending if not rev)."""
    if x is None:
        return None
    for s, c in zip([5, 4, 3, 2, 1], cuts):
        if (x <= c if rev else x >= c):
            return s
    return 0


def ys(d):
    return {int(k): v for k, v in d.items() if k.isdigit() and v is not None} if isinstance(d, dict) else {}


rows = []
for slug, d in F.items():
    u = U.get(slug)
    if not u or slug in EXCL:
        continue
    rev, fcf, om, debt, cash, sh = (ys(d.get(k, {})) for k in ['revenue', 'free-cash-flow', 'operating-margin', 'total-debt', 'cash-on-hand', 'shares-outstanding'])
    if len(rev) < 4:
        continue
    yr = max(y for y in rev if y <= 2025) if any(y <= 2025 for y in rev) else max(rev)
    mc = float(u['mcap_usd'])
    r0 = rev.get(yr - 5) or rev.get(yr - 4)
    n = 5 if rev.get(yr - 5) else 4
    cagr = ((rev[yr] / r0) ** (1 / n) - 1) * 100 if r0 and r0 > 0 and rev[yr] > 0 else None
    g1 = (rev[yr] / rev[yr - 1] - 1) * 100 if rev.get(yr - 1) and rev[yr - 1] > 0 else None
    g3 = ((rev[yr] / rev[yr - 3]) ** (1 / 3) - 1) * 100 if rev.get(yr - 3) and rev[yr - 3] > 0 and rev[yr] > 0 else None
    fm = [fcf[y] / rev[y] * 100 for y in (yr, yr - 1, yr - 2) if y in fcf and rev.get(y)]
    fcfm = sum(fm) / len(fm) if fm else None
    fpos3 = len(fm) == 3 and all(fcf[y] > 0 for y in (yr, yr - 1, yr - 2))
    f_last = fcf.get(yr)
    oml = om.get(yr)
    omr = [om[y] for y in range(yr - 4, yr + 1) if y in om]
    omrange = max(omr) - min(omr) if len(omr) >= 3 else None
    nd = (debt.get(yr, 0) - cash.get(yr, 0)) if (debt or cash) else None
    lev = None if nd is None else (-1 if nd <= 0 else (nd / f_last if f_last and f_last > 0 else 99))
    # undo stock splits: a one-year jump of >=1.8x or <=0.55x in share count is treated as a split, not dilution
    if sh:
        ks = sorted(sh)
        adj = {ks[-1]: sh[ks[-1]]}
        f = 1.0
        for a, b in zip(ks[::-1][1:], ks[::-1][:-1]):
            r = sh[b] / sh[a] if sh[a] else 1
            if r >= 1.8 or r <= 0.55:
                f *= r
            adj[a] = sh[a] * f
        sh = adj
    s0 = sh.get(yr - 5) or sh.get(yr - 4)
    shn = 5 if sh.get(yr - 5) else 4
    dil = ((sh[yr] / s0) ** (1 / shn) - 1) * 100 if s0 and sh.get(yr) else None
    fy = f_last / mc * 100 if f_last is not None and mc else None
    S = {}
    gr = None if cagr is None else (0.7 * cagr + 0.3 * (g1 if g1 is not None else cagr))
    S['grow'] = band(gr, [25, 15, 10, 5, 0])
    S['cash'] = band(fcfm, [25, 15, 8, 3, 0])
    S['debt'] = None if lev is None else (5 if lev < 0 else band(lev, [None, 1, 2, 4, 6][1:], rev=True) if False else (4 if lev < 1 else 3 if lev < 2 else 2 if lev < 4 else 1 if lev < 6 else 0))
    e1 = band(oml, [30, 20, 12, 6, 0])
    e2 = None if omrange is None else (5 if omrange < 8 else 4 if omrange < 15 else 3 if omrange < 25 else 2 if omrange < 40 else 1 if omrange < 60 else 0)
    S['edge'] = None if e1 is None else (e1 if e2 is None else 0.6 * e1 + 0.4 * e2)
    S['dil'] = None if dil is None else (5 if dil <= -2 else 4 if dil <= -0.5 else 3 if dil <= 0.5 else 2 if dil <= 2 else 1 if dil <= 4 else 0)
    S['price'] = 0 if (fy is None or fy <= 0) else band(fy, [6, 4, 3, 2, 1])
    W = {'grow': .25, 'cash': .20, 'debt': .10, 'edge': .20, 'dil': .10, 'price': .15}
    got = {k: v for k, v in S.items() if v is not None}
    total = sum(W[k] * v for k, v in got.items()) / sum(W[k] for k in got) if got else None
    size = 5 if mc >= 1e12 else 4 if mc >= 3e11 else 3 if mc >= 1.5e11 else 2 if mc >= 8e10 else 1 if mc >= 4e10 else 0
    ups = 0.5 * (S['grow'] or 0) + 0.2 * (S['edge'] or 0) + 0.1 * (S['price'] or 0) + 0.2 * (5 - size)
    rows.append({'slug': slug, 'name': u['name'], 'ticker': u['ticker'], 'country': u['country'], 'sectors': u['sectors'], 'mcap_bn': round(mc / 1e9, 1), 'year': yr,
                 'rev_bn': round(rev[yr] / 1e9, 2), 'cagr5': None if cagr is None else round(cagr, 1), 'g1': None if g1 is None else round(g1, 1), 'g3': None if g3 is None else round(g3, 1),
                 'fcf_margin3': None if fcfm is None else round(fcfm, 1), 'fcf_pos3': fpos3, 'op_margin': oml, 'om_range5': None if omrange is None else round(omrange, 1),
                 'netdebt_fcf_yrs': None if lev is None else round(lev, 2), 'dil_pa': None if dil is None else round(dil, 2), 'fcf_yield': None if fy is None else round(fy, 2),
                 **{'s_' + k: (None if v is None else round(v, 2)) for k, v in S.items()}, 'total': None if total is None else round(total, 2), 'upside': round(ups, 2),
                 'n_factors': len(got)})
rows.sort(key=lambda r: -(r['total'] or 0))
with open(os.path.join(ROOT, 'research/screen/scores.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print('scored', len(rows), 'with all 6 factors:', sum(1 for r in rows if r['n_factors'] == 6))
