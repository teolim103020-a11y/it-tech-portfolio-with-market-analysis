"""Compare three ways for a KOREAN-RESIDENT investor to hold a world-equity index core for 10 years
(section 8 of research/tax/TAX.md):
  VT   : Vanguard Total World Stock ETF, US-domiciled, NYSE Arca
  IRL  : Vanguard FTSE All-World UCITS ETF (USD) Accumulating, Irish-domiciled, London-listed (VWRA)
  KR   : a Korea-listed overseas-equity (world/developed) ETF, KRX
  IRLD : (extra) the DISTRIBUTING class of the same Irish fund (VWRL/VWRD), which avoids the open question of how
         Korea treats income retained in an accumulating foreign fund. Assumes no Irish withholding on its
         distributions to a non-Irish holder (UNVERIFIED) and no Korean credit for tax paid inside the fund.

ASSUMPTIONS (all stated; change them below):
  - ₩200M invested once at t=0, held 10 years, sold in one go at the end of year 10.
  - Index total return 7%/yr = 5% price + 2% dividend yield (gross, before any withholding), in KRW.
    FX is held flat (USD/KRW constant), so KRW and USD returns are equal. (With KRW weakening, all three
    vehicles are taxed on the FX gain too: foreign shares via 소득세법 시행령 178-5 practice, KR ETF via base price.)
  - US weight in the index 62% (ASSUMPTION, approximate FTSE All-World weight; not verified from an index factsheet).
  - Average source-country withholding on NON-US dividends inside any fund: 8% (ASSUMPTION; real rates vary by country
    and fund domicile). Kept equal across vehicles so it does not drive the ranking.
  - US withholding on US dividends: inside VT 0% (US fund); inside the Irish fund 15% (US-Ireland treaty art. 10(2)(b),
    irs.gov/pub/irs-trty/ireland.pdf, grade A); inside a Korean fund 15% (ASSUMPTION that the treaty rate applies).
  - US withholding on VT distributions to a Korean resident: 15% (US-Korea treaty art. 12(2)(a), grade A; needs W-8BEN).
  - Korean tax (law.go.kr, grade A): foreign-share gains 20% + 2% local, ₩2.5M yearly deduction (소득세법 94(1)3다,
    103, 104(1)12; 지방세법 103-3(1)12); dividends 14% + 1.4% local withheld (129(1)2나; 지방세법 103-13), foreign tax
    deducted from Korean withholding, excess not refunded (129(4)); Korean fund: fund-level foreign tax credited
    against the investor's 14%, capped at 14% of the income (129(5)-(6), 57-2); KR-ETF sale gain is dividend income
    (17(1)5; decree 26-2, 117-2(2)); financial income above ₩20M a year is taxed at progressive rates (14(3)6, 62, 55).
  - Investor has NO other comprehensive income in the sale year (base case); sensitivity with ₩50M taxable income.
    Personal deductions ignored (slightly overstates tax).
  - Costs: VT 0.06% (SEC 497K 27 Feb 2026, grade A); VWRA 0.14% from 28 Jul 2026 (Vanguard notices seen via search,
    grade B); KR world ETF 0.30% (UNVERIFIED placeholder; Korean world/developed ETF fees not found; sensitivity 0.10%).
    Trading: foreign-listed 0.25% per buy or sell (FX spread + commission, UNVERIFIED broker assumption);
    Korea-listed 0.02% (UNVERIFIED). Applied to the initial buy, reinvested dividends and the final sale.
  - US estate tax applies only to VT (US-situs). Shown as (i) tax if death at year t and (ii) an expected cost with an
    ILLUSTRATIVE 0.1% annual death probability (not age-specific). Korea's credit (상증법 29) is assumed nil because
    a ₩0.2-0.4bn holding alone leaves little Korean inheritance tax to offset (see code/us_estate_tax.py).
Run: python3 code/vehicle_compare.py
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from us_estate_tax import nra_estate_tax, usdkrw

M = 1_000_000
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 소득세법 art. 55 (law.go.kr, grade A): (over, base tax, rate)
PIT = [(0, 0, .06), (14 * M, 0.84 * M, .15), (50 * M, 6.24 * M, .24), (88 * M, 15.36 * M, .35),
       (150 * M, 37.06 * M, .38), (300 * M, 94.06 * M, .40), (500 * M, 174.06 * M, .42), (1000 * M, 384.06 * M, .45)]


def pit(x):
    for lo, b, r in reversed(PIT):
        if x > lo:
            return b + (x - lo) * r
    return 0.0


def fin_income_national_tax(F, O=0.0):
    """National income tax attributable to financial income F (all of the withheld kind) given other taxable income O.
    art. 62: if F > ₩20M, tax = max(A, B), A = pit(F-20M+O) + 20M*14%, B = F*14% + pit(O); else F*14% + pit(O).
    Returns the INCREMENT over pit(O)."""
    T = 20 * M
    if F > T:
        total = max(pit(F - T + O) + T * 0.14, F * 0.14 + pit(O))
    else:
        total = F * 0.14 + pit(O)
    return total - pit(O)


P = dict(P0=200 * M, years=10, price=0.05, div=0.02, w_us=0.62, wht_nonus=0.08,
         er=dict(VT=0.0006, IRL=0.0014, KR=0.0030, IRLD=0.0014), tc=dict(VT=0.0025, IRL=0.0025, KR=0.0002, IRLD=0.0025),
         other_income=0.0, death_q=0.001)


def run(vehicle, p=P, kr_lump=True):
    er, tc = p['er'][vehicle], p['tc'][vehicle]
    V = p['P0'] * (1 - tc)          # units bought after trading cost
    B = p['P0']                     # tax basis includes the purchase cost
    kor_tax = foreign_wht = fees = trade = 0.0
    trade += p['P0'] * tc
    D_last = leak_last = 0.0
    fx = usdkrw()[1]
    estate_if_death = {}
    exp_estate = 0.0
    surv = 1.0
    for y in range(1, p['years'] + 1):
        d = p['div'] * V
        g = p['price'] * V
        fee = er * (V + g)
        fees += fee
        us_d, non_d = d * p['w_us'], d * (1 - p['w_us'])
        if vehicle == 'VT':
            leak_fund = non_d * p['wht_nonus']               # source tax on non-US dividends inside the US fund
            D = d - leak_fund                                  # distributed
            us_wht = 0.15 * D                                  # treaty rate on the distribution
            k_nat = max(0.0, 0.14 * D - us_wht)                # 129(4): Korean withholding net of foreign tax
            k = k_nat * 1.1
            foreign_wht += leak_fund + us_wht
            kor_tax += k
            reinv = D - us_wht - k
            trade += reinv * tc
            V = V + g - fee + reinv * (1 - tc)
            B += reinv
        elif vehicle == 'IRL':
            leak_fund = us_d * 0.15 + non_d * p['wht_nonus']
            foreign_wht += leak_fund
            V = V + g - fee + (d - leak_fund)                  # accumulating: nothing paid out, no Korean tax yet
        elif vehicle == 'IRLD':
            leak_fund = us_d * 0.15 + non_d * p['wht_nonus']
            foreign_wht += leak_fund
            D = d - leak_fund
            k = 0.154 * D                                      # Korean 15.4%; fund-level tax not creditable
            kor_tax += k
            reinv = D - k
            trade += reinv * tc
            V = V + g - fee + reinv * (1 - tc)
            B += reinv
        else:  # KR
            leak_fund = us_d * 0.15 + non_d * p['wht_nonus']
            D = d - leak_fund
            foreign_wht += leak_fund
            if y < p['years']:
                k_nat = max(0.0, 0.14 * D - min(leak_fund, 0.14 * D))   # 129(5)-(6)
                k = k_nat * 1.1
                kor_tax += k
                reinv = D - k
                trade += reinv * tc
                V = V + g - fee + reinv * (1 - tc)
                B += reinv
            else:   # tax the final-year distribution together with the sale gain (same tax year)
                D_last, leak_last = D, leak_fund
                V = V + g - fee + D       # treat as received in cash at sale; added to proceeds below
                B += D                    # so that the 'gain' below excludes it; taxed separately as F component
        if vehicle == 'VT':
            usd = V / fx
            estate_if_death[y] = nra_estate_tax(usd) * fx
            exp_estate += surv * p['death_q'] * estate_if_death[y]
            surv *= (1 - p['death_q'])
    # sale at end of year
    proceeds = V * (1 - tc)
    trade += V * tc
    gain = proceeds - B
    if vehicle in ('VT', 'IRL', 'IRLD'):
        k = 0.22 * max(0.0, gain - 2.5 * M)
        kor_tax += k
        sale_tax = k
        floor_tax = None
    else:
        F = max(0.0, gain) + D_last
        nat = fin_income_national_tax(F, p['other_income'])
        credit = min(leak_last, 0.14 * D_last)                 # 57-2 credit for the last distribution's fund-level tax
        nat = max(0.0, nat - credit)
        k = nat * 1.1
        kor_tax += k
        sale_tax = k
        # lower bound if the same income could be kept at the flat 15.4% (e.g. spread over many years or low income)
        floor_tax = (max(0.0, gain) * 0.14 + max(0.0, 0.14 * D_last - credit)) * 1.1
    after_tax = proceeds - (sale_tax)
    out = dict(vehicle=vehicle, final_pre_tax=proceeds, gain=gain, sale_tax=sale_tax, korean_tax_total=kor_tax,
               foreign_wht_total=foreign_wht, fees_total=fees, trading_total=trade, after_tax_value=after_tax,
               after_tax_cagr=(after_tax / p['P0']) ** (1 / p['years']) - 1)
    if floor_tax is not None:
        out['after_tax_if_flat_15_4'] = proceeds - floor_tax
    if vehicle == 'VT':
        out['us_estate_tax_if_death_y1'] = estate_if_death[1]
        out['us_estate_tax_if_death_y5'] = estate_if_death[5]
        out['us_estate_tax_if_death_y10'] = estate_if_death[p['years']]
        out['us_estate_expected_cost_illustrative'] = exp_estate
    return out


def irl_risk_case(p=P):
    """If Korea treated the accumulating Irish fund's sale gain as fund (dividend) income instead of a share gain."""
    r = run('IRL', p)
    nat = fin_income_national_tax(max(0.0, r['gain']), p['other_income'])
    alt = r['final_pre_tax'] - nat * 1.1
    return alt


def table(p, title):
    rows = [run(v, p) for v in ('VT', 'IRL', 'KR', 'IRLD')]
    print(f'\n=== {title} ===')
    hdr = f"{'':34s}{'VT (US)':>14s}{'Irish acc':>14s}{'Korea-listed':>14s}{'Irish dist':>14s}"
    print(hdr)
    def line(label, key, fmt=lambda x: f'₩{x/M:,.1f}M'):
        vals = [fmt(r[key]) if key in r else '-' for r in rows]
        print(f'{label:34s}' + ''.join(f'{v:>14s}' for v in vals))
    line('value before sale tax', 'final_pre_tax')
    line('(a) Korean tax, 10 yrs incl. sale', 'korean_tax_total')
    line('(c) foreign withholding (lost)', 'foreign_wht_total')
    line('(d) fund fees', 'fees_total')
    line('(d) trading/FX costs', 'trading_total')
    line('AFTER-TAX value at year 10', 'after_tax_value')
    line('after-tax annual return', 'after_tax_cagr', lambda x: f'{x:.2%}')
    line('KR: after-tax if taxed flat 15.4%', 'after_tax_if_flat_15_4')
    line('(b) US estate tax if death in yr 1', 'us_estate_tax_if_death_y1')
    line('(b) US estate tax if death in yr 10', 'us_estate_tax_if_death_y10')
    line('(b) expected US estate cost (0.1%/yr)', 'us_estate_expected_cost_illustrative')
    print(f"{'IRL risk case (taxed as fund income)':34s}{'':>14s}{'₩'+format(irl_risk_case(p)/M, ',.1f')+'M':>14s}")
    return rows


if __name__ == '__main__':
    results = {}
    results['base'] = table(P, 'BASE: ₩200M, 7% total return (2% dividends), 10 years, lump sale, no other income')
    p2 = json.loads(json.dumps(P)); p2['other_income'] = 50 * M
    results['other_income_50M'] = table(p2, 'SENSITIVITY: ₩50M other taxable income in the sale year')
    p3 = json.loads(json.dumps(P)); p3['er']['KR'] = 0.0010
    results['kr_fee_0.10'] = table(p3, 'SENSITIVITY: Korea-listed ETF fee 0.10% instead of 0.30%')
    p4 = json.loads(json.dumps(P)); p4['price'] = 0.03
    results['return_5pct'] = table(p4, 'SENSITIVITY: 5% total return (3% price + 2% dividends)')
    p5 = json.loads(json.dumps(P)); p5['price'] = 0.07
    results['return_9pct'] = table(p5, 'SENSITIVITY: 9% total return (7% price + 2% dividends)')
    out = os.path.join(ROOT, 'research', 'tax', 'vehicle_compare_output.json')
    with open(out, 'w') as f:
        json.dump(dict(assumptions=P, usdkrw=usdkrw(), results=results), f, indent=1, default=float)
    print('\nsaved', out)
