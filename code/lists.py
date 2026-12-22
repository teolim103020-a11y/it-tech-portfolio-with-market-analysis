"""Build Strong 20 and High-risk 20 from research/screen/scores.csv per research/scoring_rules.md; log every drop.
Output: research/screen/lists.csv, research/screen/drops.csv"""
import csv, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = list(csv.DictReader(open(os.path.join(ROOT, 'research/screen/scores.csv'))))
f = lambda x: float(x) if x not in ('', None, 'None') else None
COMMOD = {'oil-gas', 'gold-mining', 'mining', 'coal-mining', 'silver-mining', 'steel-industry', 'steel-producers', 'aluminum'}
DUP = {'dior', 'christian-dior', 'alphabet-google-class-a'}  # holding-company / share-class duplicates
MANUAL_DROP = {
    'pinduoduo': 'share-count data inconsistent (+10%/yr); VIE structure and China capital-control risk; re-check before any purchase',
    'american-express': 'mainly a lender: balance-sheet business the cash-flow and debt rules cannot measure (same reason banks are excluded)',
    'mplx': 'pipeline partnership (MLP): K-1/partnership tax issues for foreign investors; low growth',
}


BLOCKED_SUFFIX = ('.NS', '.BO', '.JK', '.TW', '.TWO', '.SR', '.AE', '.QA', '.KW', '.BK', '.KL', '.SA', '.MX', '.JO', '.IS', '.WA', '.VN')


def access(x):
    """Practical access for a Korean retail investor (grade C: typical broker menus, not verified per broker)."""
    t = x['ticker'].upper()
    if t.endswith(BLOCKED_SUFFIX):
        return None
    if t.endswith('.SZ') and t[:3] in ('300', '301'):
        return None  # ChiNext via Connect: institutional professional investors only
    if t.endswith('.SS') and t.startswith('688'):
        return None  # STAR market via Connect: institutional professional investors only
    if '.' not in t:
        return 'US listing'
    if t.endswith(('.KS', '.KQ')):
        return 'Korea'
    if t.endswith(('.T', '.HK', '.SS', '.SZ')):
        return 'offered by major Korean brokers'
    return 'Europe/other: check your broker (or a US OTC ADR)'


def sector(x):
    s = x['sectors'].split('|')
    for k in ['semiconductors', 'software', 'internet', 'pharmaceuticals', 'biotech', 'medical-devices', 'financial-services', 'exchanges', 'luxury-goods', 'aerospace', 'defense',
              'electricity', 'utilities', 'networking-hardware', 'tech-hardware', 'e-commerce', 'automakers', 'industrial-supplies', 'engineering', 'machinery', 'tech']:
        if k in s:
            return 'healthcare' if k in ('pharmaceuticals', 'biotech', 'medical-devices') else 'financials' if k in ('financial-services', 'exchanges') else 'internet' if k in ('internet', 'e-commerce') else k
    return s[0] if s and s[0] else 'other'


drops, strong, risky = [], [], []
cnt = {}
for x in R:
    sl = x['slug']; secs = set(x['sectors'].split('|'))
    if sl in DUP:
        drops.append((x['name'], 'duplicate listing/holding company')); continue
    if sl in MANUAL_DROP:
        drops.append((x['name'], MANUAL_DROP[sl])); continue
    if x['n_factors'] not in ('5', '6'):
        drops.append((x['name'], 'insufficient data (fewer than 5 of 6 factors)')); continue
    if secs & COMMOD:
        drops.append((x['name'], 'commodity producer: cash flow reflects commodity prices, not a durable edge')); continue
    if access(x) is None:
        drops.append((x['name'], 'market not practically open to Korean retail investors (no US listing)')); continue
    if f(x['mcap_bn']) >= 50 and x['fcf_pos3'] == 'True' and len(strong) < 20:
        sec = sector(x)
        if cnt.get(sec, 0) >= 4:
            drops.append((x['name'], f'Strong: sector cap (4) for {sec} already filled by higher scores')); continue
        cnt[sec] = cnt.get(sec, 0) + 1; strong.append(x); continue
    drops.append((x['name'], 'Strong: below the cut (score %s) or <$50bn or FCF not positive 3 yrs' % x['total']))

sset = {x['slug'] for x in strong}
cnt2 = {}
cand = [x for x in R if x['slug'] not in sset and x['slug'] not in DUP and x['slug'] not in MANUAL_DROP and x['n_factors'] in ('4', '5', '6')
        and ((f(x['g3']) or -99) >= 15 or (f(x['g1']) or -99) >= 25) and not (set(x['sectors'].split('|')) & COMMOD)
        and access(x) is not None and sector(x) != 'financials' and x['slug'] not in ('anthropic',)]
VOL = {r['ticker']: f(r['vol1y']) for r in csv.DictReader(open(os.path.join(ROOT, 'research/screen/vol.csv')))}
def vscore(v):
    return None if v is None else 5 if v >= 70 else 4 if v >= 55 else 3 if v >= 45 else 2 if v >= 35 else 1 if v >= 25 else 0
for x in cand:
    vs = vscore(VOL.get(x['ticker']))
    x['vol1y'] = VOL.get(x['ticker'])
    x['risk_score'] = round(0.45 * (f(x['s_grow']) or 0) + 0.15 * (f(x['s_edge']) or 0) + 0.10 * (f(x['s_price']) or 0) + 0.30 * (vs if vs is not None else 0), 2)
cand = [x for x in cand if x['vol1y'] is not None and x['vol1y'] >= 35]
cand.sort(key=lambda x: -x['risk_score'])
for x in cand:
    if len(risky) >= 20:
        break
    sec = sector(x)
    if cnt2.get(sec, 0) >= 5:
        continue
    cnt2[sec] = cnt2.get(sec, 0) + 1; risky.append(x)
cols = ['list', 'name', 'ticker', 'country', 'access', 'sector', 'mcap_bn', 'cagr5', 'g1', 'g3', 'fcf_margin3', 'op_margin', 'dil_pa', 'fcf_yield', 'total', 'vol1y', 'risk_score']
with open(os.path.join(ROOT, 'research/screen/lists.csv'), 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(cols)
    for L, xs in (('strong', strong), ('risky', risky)):
        for x in xs:
            w.writerow([L, x['name'], x['ticker'], x['country'], access(x), sector(x)] + [x.get(c, '') for c in cols[6:]])
with open(os.path.join(ROOT, 'research/screen/drops.csv'), 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['name', 'reason']); w.writerows(drops)
print('strong', len(strong), 'risky', len(risky), 'risky candidates', len(cand), 'drops logged', len(drops))
for L, xs in (('STRONG', strong), ('RISKY', risky)):
    print(L)
    for x in xs:
        print(f"  {x['name'][:30]:30s} {x['ticker']:9s} {x['country'][:7]:7s} mc{f(x['mcap_bn']):6.0f} g5 {x['cagr5']:>5} g1 {x['g1']:>6} fcfm {x['fcf_margin3']:>6} om {x['op_margin']:>6} dil {x['dil_pa']:>5} fy {x['fcf_yield']:>6} T {x['total']} vol {x.get('vol1y','')} R {x.get('risk_score','')} {sector(x)}")
