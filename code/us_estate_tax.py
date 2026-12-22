"""US federal estate tax for a nonresident, non-citizen (NRNC) decedent: claim C49, section 6 of research/tax/TAX.md.

Sources (all read on 10 Dec 2026, grade A):
  - IRS Instructions for Form 706-NA (Rev. 09/2025; page reviewed 30 Apr 2026) https://www.irs.gov/instructions/i706na
      * "stock of corporations organized in or under U.S. law is property located in the United States, and all other
         corporate stock is property located outside the United States" (situs rule)
      * RIC look-through exception applied only to decedents dying after 2004 and before 2012
      * "In general, the maximum unified credit is $13,000"  (= tax on $60,000)
      * File within 9 months after death; death-tax treaties listed: Australia, Austria, Canada, Denmark, Finland,
        France, Germany, Greece, Ireland, Italy, Japan, Netherlands, South Africa, Switzerland, United Kingdom (no Korea)
  - IRS Instructions for Form 706 (Rev. 07/2026) https://www.irs.gov/instructions/i706 : Table A, Unified Rate Schedule
  - IRS FAQ on estate taxes for nonresidents (reviewed 20 Sep 2026): $60,000 filing threshold for Form 706-NA
  - USD/KRW 1,317.46 on 4 Dec 2026: FRED DEXKOUS (cached data/fx/fred_DEXKOUS.csv, fetched 2026-12-10)
Korean side (law.go.kr, grade A): 상속세 및 증여세법 art. 29 + decree art. 21: Korea credits foreign inheritance tax on
assets located abroad, capped at Korean tax x (foreign-taxed base / Korean tax base). Under art. 5(1)6 shares are located
where the issuing company has its head office.
Run: python3 code/us_estate_tax.py
"""
import csv, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gift_tax import inheritance_tax, M  # Korean side

# Table A (Form 706 instructions, Rev. 07/2026): (over, base tax, rate on excess)
TABLE_A = [(0, 0, .18), (10_000, 1_800, .20), (20_000, 3_800, .22), (40_000, 8_200, .24), (60_000, 13_000, .26),
           (80_000, 18_200, .28), (100_000, 23_800, .30), (150_000, 38_800, .32), (250_000, 70_800, .34),
           (500_000, 155_800, .37), (750_000, 248_300, .39), (1_000_000, 345_800, .40)]
UNIFIED_CREDIT_NRA = 13_000
FILING_THRESHOLD = 60_000


def tentative_tax(x):
    for lo, base, r in reversed(TABLE_A):
        if x > lo:
            return base + (x - lo) * r
    return 0.0


def nra_estate_tax(us_situs_taxable):
    """Net US estate tax on the US-situs taxable estate of an NRNC with no treaty (e.g. a Korean resident)."""
    return max(0.0, tentative_tax(us_situs_taxable) - UNIFIED_CREDIT_NRA)


def usdkrw():
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'fx', 'fred_DEXKOUS.csv')
    rows = [r for r in csv.reader(open(path))][1:]
    rows = [(d, float(v)) for d, v in rows if v not in ('', '.')]
    return rows[-1]


if __name__ == '__main__':
    assert tentative_tax(60_000) == UNIFIED_CREDIT_NRA  # the $13,000 credit equals the tax on $60,000
    d, fx = usdkrw()
    print(f'USD/KRW {fx} on {d} (FRED DEXKOUS)')

    print('\n=== C49 worked example: $380,000 of US-situs assets (e.g. US shares / US-domiciled ETFs), no deductions ===')
    x = 380_000
    t = tentative_tax(x)
    net = nra_estate_tax(x)
    print(f'  tentative tax  ${t:,.0f}  (= $70,800 + 34% x ${x-250_000:,})')
    print(f'  unified credit -${UNIFIED_CREDIT_NRA:,}')
    print(f'  net US estate tax ${net:,.0f}  = {net/x:.1%} of the US assets  ≈ ₩{net*fx/M:,.0f}M at {fx}')
    print(f'  Form 706-NA required (US-situs gross estate > ${FILING_THRESHOLD:,}); due 9 months after death')

    print('\n=== Tax at other US-situs values ===')
    for v in (60_000, 100_000, 151_808, 250_000, 500_000, 1_000_000, 2_000_000):
        n = nra_estate_tax(v)
        print(f'  ${v:>9,}: ${n:>9,.0f}  ({n/v if v else 0:5.1%})  ≈ ₩{n*fx/M:,.0f}M')

    print('\n=== Does Korea give the money back? (art. 29 credit) ===')
    us_krw = x * fx
    for total_estate in (us_krw + 100 * M, 1500 * M, 3000 * M):
        no_cr = inheritance_tax(total_estate, net_financial_assets=total_estate)
        with_cr = inheritance_tax(total_estate, net_financial_assets=total_estate,
                                  foreign_taxed_base=us_krw, foreign_tax_paid=net * fx)
        extra = net * fx - (no_cr['payable'] - with_cr['payable'])
        print(f'  worldwide estate ₩{total_estate/M:,.0f}M: Korean tax before credit ₩{no_cr["payable"]/M:,.1f}M, '
              f'after US credit ₩{with_cr["payable"]/M:,.1f}M; US tax ₩{net*fx/M:,.0f}M; '
              f'net extra cost of holding US-situs assets ₩{extra/M:,.0f}M')
    print('  (no spouse; all assets financial; filing credits applied; simplified art. 22/29 caps)')

    print('\n=== Same money in non-US-situs vehicles (Irish UCITS ETF, Korea-listed ETF): US estate tax = $0 ===')
