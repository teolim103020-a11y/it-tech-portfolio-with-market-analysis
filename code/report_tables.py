"""Render the Strong 20 / High-risk 20 tables for REPORT.md from research/screen/lists.csv (no hand-typed numbers)."""
import csv, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = list(csv.DictReader(open(os.path.join(ROOT, 'research/screen/lists.csv'))))
WHY = {  # what the business is (descriptive, not a forecast)
 'BKNG': 'World\'s largest online travel booker', 'ADBE': 'Creative and document software (fell 43% in 2026 on AI fears)', 'MELI': 'Latin America\'s Amazon + payments + lending',
 'NVO': 'Obesity and diabetes drugs (Wegovy, Ozempic)', 'RMS.PA': 'Luxury leather goods with years-long waiting lists', '0388.HK': 'Hong Kong\'s stock exchange operator',
 'INTU': 'TurboTax, QuickBooks, Credit Karma', 'ASML': 'Sole maker of EUV chip-printing machines', 'LRCX': 'Chip etching and deposition machines',
 'ABNB': 'Home-sharing marketplace', 'MA': 'Card payment network', 'KLAC': 'Chip inspection machines', 'QCOM': 'Phone and edge-AI chips, licensing',
 'DB1.DE': 'Frankfurt exchange, clearing, index data', 'NTES': 'Chinese online games', 'TCEHY': 'WeChat, games, cloud (also 0700.HK)', 'NOW': 'Enterprise workflow software (fell 48% in 2026)',
 'ANET': 'Data-centre network switches', 'APH': 'Connectors and cables for AI servers', 'RACE': 'Luxury sports cars, strict volume control',
 '6857.T': 'Chip testing machines (AI chips need far more testing)', 'RDDT': 'Online communities; data licensing to AI firms', 'HOOD': 'Retail trading app',
 '000660.KS': 'High-bandwidth memory leader for AI chips', 'MPWR': 'Power chips for AI servers', '012450.KS': 'Korean defence, engines, space', 'DDOG': 'Cloud monitoring software',
 'RBLX': 'User-made games platform (still loss-making)', 'AMD': 'AI GPUs and server CPUs, #2 to NVIDIA', 'OKTA': 'Identity and login security', 'VRT': 'Power and liquid cooling for data centres',
 '6920.T': 'Mask inspection tools for leading-edge chips', 'ZS': 'Cloud security', 'SE': 'Shopee e-commerce, Garena games, SeaMoney (SE Asia)', 'APP': 'Mobile ad-targeting software',
 'BE': 'Fuel-cell on-site power for data centres (not yet free-cash-flow positive)', 'PLTR': 'AI data software for governments and firms', 'CLS': 'Builds AI servers and network gear for hyperscalers',
 '601138.SS': 'Foxconn unit assembling AI servers', 'FSLR': 'US solar panel maker',
}
f = lambda x: '–' if x in ('', 'None', None) else x


def table(kind):
    rows = [x for x in L if x['list'] == kind]
    if kind == 'strong':
        out = ['| # | Company (ticker) | What it does | Value $bn | Sales growth 5y/yr | FCF margin | Op. margin | Shares/yr | FCF yield | Score /5 | Where to buy |', '|---|---|---|---|---|---|---|---|---|---|---|']
        for i, x in enumerate(rows, 1):
            out.append(f"| {i} | {x['name']} ({x['ticker']}) | {WHY.get(x['ticker'], '')} | {f(x['mcap_bn'])} | {f(x['cagr5'])}% | {f(x['fcf_margin3'])}% | {f(x['op_margin'])}% | {f(x['dil_pa'])}% | {f(x['fcf_yield'])}% | {x['total']} | {x['access']} |")
    else:
        out = ['| # | Company (ticker) | What it does | Value $bn | Sales growth 5y/yr | Last year | FCF margin | Price swings (1-yr vol) | Risk score /5 | Where to buy |', '|---|---|---|---|---|---|---|---|---|---|']
        for i, x in enumerate(rows, 1):
            out.append(f"| {i} | {x['name']} ({x['ticker']}) | {WHY.get(x['ticker'], '')} | {f(x['mcap_bn'])} | {f(x['cagr5'])}% | {f(x['g1'])}% | {f(x['fcf_margin3'])}% | {f(x['vol1y'])}% | {x['risk_score']} | {x['access']} |")
    return '\n'.join(out)


if __name__ == '__main__':
    open(os.path.join(ROOT, 'research/screen/table_strong.md'), 'w').write(table('strong'))
    open(os.path.join(ROOT, 'research/screen/table_risky.md'), 'w').write(table('risky'))
    print('missing one-liners:', [x['ticker'] for x in L if x['ticker'] not in WHY])
