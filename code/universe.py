"""Build the worldwide screening universe (step T2b).
Source: companiesmarketcap.com ranking + category pages (secondary source, grade B), fetched 10 Dec 2026, cached under data/misc/cmc/.
Output: research/screen/universe_all.csv (top 2000 with sector tags) and research/screen/universe.csv (the screened set).
"""
import sys, re, csv, os, html
sys.path.insert(0, os.path.dirname(__file__))
from fetch import cached

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAP = 0.8

def rank_page(n):
    url = 'https://companiesmarketcap.com/' if n == 1 else f'https://companiesmarketcap.com/page/{n}/'
    h = cached(f'misc/cmc/rank_{n}.html', url, min_gap=GAP)
    rows = []
    for tr in re.findall(r'<tr>(.*?)</tr>', h, flags=re.S):
        m = re.search(r'href="/([^/"]+)/(?:overview|marketcap)/"><div class="company-name">(.*?)</div><div class="company-code"><span class="rank">(\d+)</span>(.*?)</div>', tr, flags=re.S)
        if not m:
            continue
        mc = re.search(r'<td class="td-right" data-sort="(\d+)">', tr)
        ctry = re.findall(r'<span class="responsive-hidden">(.*?)</span>', tr)
        rows.append({'rank': int(m.group(3)), 'slug': m.group(1), 'name': html.unescape(m.group(2)).strip(), 'ticker': html.unescape(m.group(4)).strip(),
                     'mcap_usd': int(mc.group(1)) if mc else None, 'country': html.unescape(ctry[-1]) if ctry else ''})
    return rows

# sector categories used for tagging (company categories only; no ETFs, countries or currencies)
SECTORS = {
 'semiconductors': 'semiconductors/largest-semiconductor-companies-by-market-cap', 'software': 'software/largest-software-companies-by-market-cap',
 'internet': 'internet/largest-internet-companies-by-market-cap', 'tech': 'tech/largest-tech-companies-by-market-cap',
 'it-security': 'it-security/largest-companies-by-market-cap', 'it-services': 'it-services/largest-it-service-companies-by-market-cap',
 'networking-hardware': 'networking-hardware/largest-companies-by-market-cap', 'tech-hardware': 'tech-hardware/largest-tech-hardware-companies-by-market-cap',
 'electronics': 'electronics/largest-electronic-manufacturing-by-market-cap', 'artificial-intelligence': 'artificial-intelligence/largest-ai-companies-by-marketcap',
 'video-games': 'video-games/largest-video-game-companies-by-market-cap', 'e-commerce': 'e-commerce/largest-e-commerce-companies-by-market-cap',
 'healthcare': 'healthcare/largest-healthcare-companies-by-market-cap', 'pharmaceuticals': 'pharmaceuticals/largest-pharmaceutical-companies-by-market-cap',
 'biotech': 'biotech/largest-companies-by-market-cap', 'medical-devices': 'medical-devices/largest-medical-device-companies-by-market-cap',
 'diagnostics': 'diagnostics/largest-companies-by-market-cap', 'scientific-instruments': 'scientific-and-technical-instruments/largest-scientific-and-technical-instrument-companies-by-market-cap',
 'robotics': 'robotics/largest-companies-by-market-cap', 'aerospace': 'aerospace/largest-companies-by-market-cap', 'defense': 'defense-contractors/largest-companies-by-market-cap',
 'electricity': 'electricity/largest-electricity-companies-by-market-cap', 'utilities': 'utility-companies/largest-companies-by-market-cap',
 'renewable-energy': 'renewable-energy/largest-companies-by-market-cap', 'oil-gas': 'oil-gas/largest-oil-and-gas-companies-by-market-cap', 'energy': 'energy/largest-companies-by-market-cap',
 'electric-vehicles': 'electric-vehicles/largest-ev-companies-by-market-cap', 'automakers': 'automakers/largest-automakers-by-market-cap', 'batteries': 'batteries/largest-battery-companies-by-market-cap',
 'banks': 'banks/largest-banks-by-market-cap', 'insurance': 'insurance/largest-insurance-companies-by-market-cap', 'financial-services': 'financial-services/largest-financial-service-companies-by-market-cap',
 'asset-management': 'asset-management/largest-asset-management-companies-by-market-cap', 'investment': 'investment/largest-investment-companies-by-market-cap',
 'exchanges': 'stock-exchanges/largest-stock-exchange-companies-by-market-cap', 'reit': 'reit/largest-reits-by-market-cap', 'real-estate': 'real-estate/largest-real-estate-companies-by-market-cap',
 'retail': 'retail/largest-retail-companies-by-market-cap', 'luxury-goods': 'luxury-goods/largest-luxury-goods-companies-by-market-cap', 'consumer-goods': 'consumer-goods/largest-consumer-goods-companies-by-market-cap',
 'food': 'food/largest-food-companies-by-market-cap', 'beverages': 'beverages/largest-beverage-companies-by-market-cap', 'tobacco': 'tobacco/largest-tobacco-companies-by-market-cap',
 'restaurants': 'restaurant-chains/largest-restaurant-chain-companies-by-market-cap', 'telecom': 'telecommunication/largest-telecommunication-companies-by-market-cap',
 'mining': 'mining/largest-mining-companies-by-market-cap', 'chemicals': 'chemicals/largest-chemical-companies-by-market-cap', 'machinery': 'machinery-manufacturing/largest-machinery-manufacturing-companies-by-market-cap',
 'manufacturing': 'manufacturing/largest-manufacturing-companies-by-market-cap', 'construction': 'construction/largest-construction-companies-by-market-cap',
 'engineering': 'engineering/largest-companies-by-market-cap', 'transportation': 'transportation/largest-transportation-companies-by-market-cap', 'railways': 'railways/largest-railways-companies-by-market-cap',
 'conglomerate': 'conglomerate/largest-companies-by-market-cap', 'media': 'media-press/largest-media-and-press-companies-by-market-cap', 'entertainment': 'entertainment/largest-entertainment-companies-by-market-cap',
 'professional-services': 'professional-services/largest-professional-service-companies-by-market-cap', 'travel': 'travel/largest-travel-companies-by-market-cap',
 'online-travel': 'online-travel/largest-companies-by-market-cap', 'ridesharing': 'ridesharing/largest-companies-by-market-cap', 'delivery': 'delivery-services/largest-delivery-companies-by-market-cap',
 'industrial-supplies': 'industrial-supplies/largest-industrial-supply-companies-by-market-cap', 'gold-mining': 'gold-mining/largest-gold-mining-companies-by-market-cap',
 'uranium': 'uranium/largest-uranium-companies-by-marketcap', 'autonomous-driving': 'autonomous-driving/largest-autonomous-driving-companies-by-market-cap',
 'shipbuilding': 'shipbuilding/largest-shipbuilding-companies-by-marketcap', 'wire-cable': 'wire-and-cable-manufacturers/largest-companies-by-market-cap',
 'airlines': 'airlines/largest-airlines-by-market-cap', 'medical-care': 'medical-care-facilities/largest-companies-by-market-cap', 'telecom-equipment': 'telecommunications-equipment/largest-companies-by-market-cap',
}
GROWTH_SECTORS = {'semiconductors', 'software', 'internet', 'tech', 'it-security', 'it-services', 'networking-hardware', 'tech-hardware', 'electronics', 'artificial-intelligence',
                  'video-games', 'e-commerce', 'healthcare', 'pharmaceuticals', 'biotech', 'medical-devices', 'diagnostics', 'scientific-instruments', 'robotics', 'aerospace', 'defense',
                  'renewable-energy', 'electricity', 'electric-vehicles', 'batteries', 'exchanges', 'financial-services', 'luxury-goods', 'online-travel', 'ridesharing', 'autonomous-driving',
                  'uranium', 'wire-cable', 'telecom-equipment', 'industrial-supplies', 'engineering'}


def category(slug, path, pages=3):
    out = []
    for p in range(1, pages + 1):
        url = f'https://companiesmarketcap.com/{path}/' + ('' if p == 1 else f'?page={p}')
        try:
            h = cached(f'misc/cmc/cat_{slug}_{p}.html', url, min_gap=GAP)
        except Exception:
            break
        got = re.findall(r'href="/([^/"]+)/(?:overview|marketcap)/"', h)
        new = [g for g in got if g not in out]
        if not new:
            break
        out += new
        if len(got) < 90:
            break
    return out


if __name__ == '__main__':
    allr = []
    for n in range(1, 21):
        allr += rank_page(n)
    by = {r['slug']: r for r in allr}
    print('ranked', len(allr))
    tags = {}
    for k, path in SECTORS.items():
        for s in category(k, path):
            tags.setdefault(s, []).append(k)
    for r in allr:
        r['sectors'] = '|'.join(tags.get(r['slug'], []))
    os.makedirs(os.path.join(ROOT, 'research/screen'), exist_ok=True)
    cols = ['rank', 'slug', 'name', 'ticker', 'mcap_usd', 'country', 'sectors']
    with open(os.path.join(ROOT, 'research/screen/universe_all.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, cols); w.writeheader(); w.writerows(allr)
    print('tagged', sum(1 for r in allr if r['sectors']), 'of', len(allr))
