"""Fetch annual fundamentals for the screen set from companiesmarketcap.com (secondary source, grade B; values in USD).
Stage 1: revenue + free-cash-flow for all; stage 2: operating-margin, total-debt, cash-on-hand, shares-outstanding for all.
Cached under data/misc/cmc/co/<slug>/<metric>.html; parsed to research/screen/fund_raw.json.
Usage: python3 fundamentals.py [stage]
"""
import sys, re, os, json, csv
sys.path.insert(0, os.path.dirname(__file__))
from fetch import cached

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAP = 0.3
FIN = {'banks', 'insurance', 'reit', 'real-estate', 'asset-management', 'investment'}
GROW = {'semiconductors', 'software', 'internet', 'tech', 'it-security', 'it-services', 'networking-hardware', 'tech-hardware', 'electronics', 'artificial-intelligence', 'video-games',
        'e-commerce', 'healthcare', 'pharmaceuticals', 'biotech', 'medical-devices', 'diagnostics', 'scientific-instruments', 'robotics', 'aerospace', 'defense', 'renewable-energy',
        'electricity', 'electric-vehicles', 'batteries', 'exchanges', 'financial-services', 'luxury-goods', 'online-travel', 'ridesharing', 'autonomous-driving', 'uranium', 'wire-cable',
        'telecom-equipment', 'industrial-supplies', 'engineering'}
EXTRA_GROWTH = {'vertiv-holdings', 'rockwell-automation', 'corning', 'parker-hannifin', 'trane-technologies'}  # untagged but relevant


def secs(x):
    return set(filter(None, x['sectors'].split('|')))


def screen_set():
    rows = list(csv.DictReader(open(os.path.join(ROOT, 'research/screen/universe_all.csv'))))
    keep, excluded = [], []
    for x in rows:
        rk, mc, s = int(x['rank']), float(x['mcap_usd'] or 0), secs(x)
        is_fin = bool(s & FIN) and not (s & (GROW - {'financial-services', 'exchanges'}))
        if rk <= 500:
            (excluded if is_fin else keep).append(x)
        elif mc >= 15e9 and ((s & GROW) or x['slug'] in EXTRA_GROWTH) and not is_fin:
            keep.append(x)
    return keep, excluded


MULT = {'T': 1e12, 'B': 1e9, 'M': 1e6, 'K': 1e3, '': 1.0}


def _num(txt):
    txt = re.sub(r'<[^>]+>', '', txt).replace(',', '').replace('$', '').strip()
    m = re.match(r'(-?[\d.]+)\s*([TBMK]?)\s*(%?)', txt)
    if not m:
        return None
    return float(m.group(1)) * (1 if m.group(3) else MULT[m.group(2)])


def parse_table(h):
    """Parse either page layout: 'fund-table' (data-csv values) or plain 'table' (text values)."""
    out = {}
    tb = re.search(r'<table class="table fund-table.*?</table>', h, flags=re.S) or re.search(r'<table class="table".*?</table>', h, flags=re.S)
    if not tb:
        return out
    for tr in re.findall(r'<tr>(.*?)</tr>', tb.group(0), flags=re.S):
        tds = re.findall(r'<td[^>]*>(.*?)</td>', tr, flags=re.S)
        if len(tds) < 2:
            continue
        y = re.search(r'(\d{4})', re.sub(r'<[^>]+>', ' ', tds[0]))
        if not y:
            continue
        v = re.search(r'data-csv="(-?[\d.eE+]+)"', tr)
        if v:
            val = float(v.group(1))
        else:
            val = _num(tds[1])
        if val is not None and y.group(1) not in out:
            out[y.group(1)] = val
    return out


METRICS1 = ['revenue', 'free-cash-flow']
METRICS2 = ['operating-margin', 'total-debt', 'cash-on-hand', 'shares-outstanding']


def fetch_company(slug, metrics):
    d = {}
    for m in metrics:
        try:
            h = cached(f'misc/cmc/co/{slug}/{m}.html', f'https://companiesmarketcap.com/{slug}/{m}/', min_gap=GAP)
            d[m] = parse_table(h)
        except Exception as e:
            d[m] = {'_error': str(e)[:80]}
    return d


if __name__ == '__main__':
    stage = sys.argv[1] if len(sys.argv) > 1 else '1'
    keep, excluded = screen_set()
    print('screen set', len(keep), 'excluded financials', len(excluded), flush=True)
    path = os.path.join(ROOT, 'research/screen/fund_raw.json')
    data = json.load(open(path)) if os.path.exists(path) else {}
    mets = METRICS1 if stage == '1' else METRICS2
    if stage != '1':
        def ok(sl):
            d0 = data.get(sl, {}); r = {int(k): v for k, v in d0.get('revenue', {}).items() if k.isdigit()}; f = {int(k): v for k, v in d0.get('free-cash-flow', {}).items() if k.isdigit()}
            if len(r) < 4: return False
            y = max(k for k in r if k <= 2025); r0 = r.get(y - 4)
            g = ((r[y] / r0) ** 0.25 - 1) if r0 and r0 > 0 and r[y] > 0 else -1
            fm = f.get(y, 0) / r[y] if r[y] else -1
            return g > 0.0 or fm > 0.05
        skipped = [x for x in keep if not ok(x['slug'])]
        json.dump([{'slug': x['slug'], 'name': x['name'], 'reason': 'revenue shrank over 4 years and FCF margin <= 5% (or < 4 years of data)'} for x in skipped], open(os.path.join(ROOT, 'research/screen/prefilter_drops.json'), 'w'), indent=0)
        keep = [x for x in keep if ok(x['slug'])]
        print('stage 2 for', len(keep), 'skipped', len(skipped), flush=True)
    for i, x in enumerate(keep):
        d = data.setdefault(x['slug'], {})
        d.update(fetch_company(x['slug'], mets))
        if i % 25 == 0:
            json.dump(data, open(path, 'w'))
            print(i, x['name'], {k: len(v) for k, v in d.items()}, flush=True)
    json.dump(data, open(path, 'w'))
    print('done stage', stage, flush=True)
