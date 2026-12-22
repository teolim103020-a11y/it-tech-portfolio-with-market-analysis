"""Korean gift tax and inheritance tax calculator (claim C32 and section 5 of research/tax/TAX.md).

Every rule below was read on 10 Dec 2026 from the statute text on law.go.kr (grade A):
  Inheritance and Gift Tax Act (상속세 및 증여세법), version in force: [시행 2026. 1. 2.] [법률 제21065호, 2025. 10. 1.]
  https://www.law.go.kr/법령/상속세및증여세법   (cached: data/misc/law_inh_gift_act_body.html)
  - art. 26  rate table (10/20/30/40/50%), shared by gift tax via art. 56
  - art. 47(2) gifts from the same person in the past 10 years are added back
               (a parent's spouse counts as the same person when the donor is a direct ascendant)
  - art. 53  gift deduction per 10 years: from a direct ascendant 50M won (20M won if the donee is a minor)
  - art. 53-2 separate 100M won marriage/childbirth deduction (not modelled; mentioned only)
  - art. 55(2) no gift tax if the tax base is under 500,000 won
  - art. 57  +30% surcharge when the donee is a grandchild (or further) and not a child (40% if minor and gift > 2bn won)
  - art. 58  credit for gift tax on earlier gifts that are added back (capped pro rata)
  - art. 69(2) 3% credit on the computed tax (after other credits) when the return is filed on time (art. 68: within 3 months after the end of the month of the gift)
  Inheritance tax:
  - art. 3   resident decedent: ALL estate assets, worldwide
  - art. 13(1) gifts to heirs within 10 years before death (5 years for non-heirs) are added to the estate
  - art. 18  basic deduction 200M won; art. 20 other personal deductions; art. 21 lump-sum deduction:
             the larger of (art. 18 + art. 20) and 500M won (not if the spouse inherits alone)
  - art. 19(4) spouse deduction at least 500M won (up to 3bn won, statutory share limit)
  - art. 22  net financial assets deduction: 20% of net financial assets (min 20M won), capped at 200M won
  - art. 28  credit for gift tax on added-back gifts; art. 29 + decree art. 21: foreign inheritance tax credit, pro rata
  - art. 69(1) 3% filing credit (art. 67: return within 6 months after the end of the month of death; 9 months if abroad)
Run:  python3 code/gift_tax.py
"""

M = 1_000_000  # one million won

# art. 26 table: (lower bound, base tax at lower bound, marginal rate)
BRACKETS = [(0, 0, 0.10), (100 * M, 10 * M, 0.20), (500 * M, 90 * M, 0.30),
            (1000 * M, 240 * M, 0.40), (3000 * M, 1040 * M, 0.50)]


def rate_tax(base):
    """Tax on a tax base under art. 26 (gift tax uses the same table, art. 56)."""
    if base <= 0:
        return 0.0
    tax = 0.0
    for lo, base_tax, r in reversed(BRACKETS):
        if base > lo:
            tax = base_tax + (base - lo) * r
            break
    return tax


def _check_table():
    # the statute states the cumulative tax at each bracket boundary; recompute it
    assert rate_tax(100 * M) == 10 * M
    assert rate_tax(500 * M) == 90 * M
    assert rate_tax(1000 * M) == 240 * M
    assert rate_tax(3000 * M) == 1040 * M


def gift_tax(gift, prior_gifts_10y=0.0, prior_tax_computed=0.0, deduction_limit=50 * M,
             deduction_used_10y=0.0, grandchild=False, minor=False, filed_on_time=True):
    """Gift tax payable on a new gift.

    prior_gifts_10y     : value (at the earlier gift dates) of gifts from the same donor (parents count as one) in the last 10 years
    prior_tax_computed  : gift tax computed on those earlier gifts (art. 58 credit)
    deduction_limit     : art. 53 limit per 10 years (50M adult child from parent, 20M minor)
    deduction_used_10y  : deduction already used in the last 10 years
    """
    taxable_value = gift + prior_gifts_10y                       # art. 47(1)+(2)
    # art. 53: one deduction per 10 years. When earlier gifts are added back, it is applied once to the combined
    # amount; otherwise only the unused part of the 10-year limit is available.
    if prior_gifts_10y:
        deduction = deduction_limit
    else:
        deduction = max(0.0, deduction_limit - deduction_used_10y)
    base = max(0.0, taxable_value - deduction)                  # art. 55(1)4
    if base < 0.5 * M:                                           # art. 55(2)
        return dict(base=base, computed=0.0, surcharge=0.0, prior_credit=0.0, filing_credit=0.0, payable=0.0)
    computed = rate_tax(base)                                    # art. 56
    surcharge = 0.0
    if grandchild:                                               # art. 57
        surcharge = computed * (0.40 if (minor and gift > 2000 * M) else 0.30)
    # art. 58 credit: tax computed on the added-back gifts, capped pro rata to their share of the base
    prior_credit = 0.0
    if prior_gifts_10y:
        prior_base = max(0.0, prior_gifts_10y - deduction)
        cap = computed * (prior_base / base) if base else 0.0
        prior_credit = min(prior_tax_computed, cap)
    after = computed + surcharge - prior_credit
    filing_credit = 0.03 * after if filed_on_time else 0.0       # art. 69(2)
    payable = after - filing_credit
    return dict(base=base, computed=computed, surcharge=surcharge, prior_credit=prior_credit,
                filing_credit=filing_credit, payable=payable)


def inheritance_tax(estate_worldwide, net_financial_assets, spouse_inherits=None, other_personal_deductions=0.0,
                    added_back_gifts=0.0, gift_tax_credit=0.0, foreign_taxed_base=0.0, foreign_tax_paid=0.0,
                    filed_on_time=True, skip_generation=False):
    """Korean inheritance tax for a RESIDENT decedent (art. 3: worldwide estate).

    spouse_inherits : None if no spouse; otherwise the amount the spouse actually inherits (art. 19)
    foreign_taxed_base / foreign_tax_paid : e.g. US-situs assets and the US estate tax paid on them (art. 29, decree art. 21)
    Simplifications: no debts/funeral costs; heirs are not only the spouse; no business/farm deductions.
    """
    gross = estate_worldwide + added_back_gifts                  # art. 13
    lump = max(200 * M + other_personal_deductions, 500 * M)     # arts. 18, 20, 21
    spouse = 0.0
    if spouse_inherits is not None:
        spouse = max(500 * M, min(spouse_inherits, 3000 * M))   # art. 19 (statutory-share limit not modelled)
    nfa = net_financial_assets
    fin = 0.0                                                    # art. 22
    if nfa > 20 * M:
        fin = min(max(0.2 * nfa, 20 * M), 200 * M)
    elif nfa > 0:
        fin = nfa
    base = max(0.0, gross - lump - spouse - fin)
    computed = rate_tax(base)                                    # art. 26
    if skip_generation:
        computed *= 1.30                                         # art. 27 (simplified: all to grandchildren)
    credit_gift = min(gift_tax_credit, computed)                 # art. 28 (cap simplified)
    credit_foreign = 0.0
    if foreign_tax_paid and base > 0:                            # art. 29 + decree art. 21
        credit_foreign = min(foreign_tax_paid, computed * min(1.0, foreign_taxed_base / base))
    after = max(0.0, computed - credit_gift - credit_foreign)
    filing = 0.03 * after if filed_on_time else 0.0              # art. 69(1)
    return dict(gross=gross, deductions=lump + spouse + fin, lump=lump, spouse=spouse, financial=fin, base=base,
                computed=computed, credit_gift=credit_gift, credit_foreign=credit_foreign, filing_credit=filing,
                payable=after - filing)


def won(x):
    return f"₩{x/M:,.1f}M"


if __name__ == '__main__':
    _check_table()
    print('=== C32: ₩500M gift from a parent to an adult child, no earlier gifts, filed on time ===')
    r = gift_tax(500 * M)
    for k, v in r.items():
        print(f'  {k:14s} {won(v)}')
    assert abs(r['payable'] - 77.6 * M) < 1
    print('  -> C32 "≈ ₩77.6M after the 3% credit" CONFIRMED by computation.')

    print('\n=== Same gift to a minor (₩20M deduction) and to a grandchild (art. 57 +30%) ===')
    print('  minor child      :', won(gift_tax(500 * M, deduction_limit=20 * M)['payable']))
    print('  adult grandchild :', won(gift_tax(500 * M, grandchild=True)['payable']))
    print('  late filing (no 3% credit):', won(gift_tax(500 * M, filed_on_time=False)['payable']))

    print('\n=== Future top-up from the parents (father and mother count as one donor, art. 47(2)) ===')
    first = gift_tax(500 * M)
    for extra in (50 * M, 100 * M, 200 * M, 500 * M):
        within = gift_tax(extra, prior_gifts_10y=500 * M, prior_tax_computed=first['computed'])
        after10 = gift_tax(extra)  # more than 10 years after the first gift: fresh ₩50M deduction, no add-back
        print(f'  top-up {won(extra):>9s}: within 10 yrs tax {won(within["payable"]):>9s} '
              f'({within["payable"]/extra:5.1%} of top-up) | after 10 yrs {won(after10["payable"]):>9s} '
              f'({after10["payable"]/extra:5.1%})')

    print('\n=== Inheritance tax if the INVESTOR dies (resident: worldwide estate), filed on time ===')
    for estate, label in ((500 * M, 'portfolio only ₩500M'), (800 * M, '₩800M (portfolio grown)'),
                          (1500 * M, '₩1.5bn'), (3000 * M, '₩3bn')):
        no_sp = inheritance_tax(estate, net_financial_assets=estate)
        sp = inheritance_tax(estate, net_financial_assets=estate, spouse_inherits=estate * 0.4)
        print(f'  {label:26s} no spouse: {won(no_sp["payable"]):>9s} | with spouse inheriting 40%: {won(sp["payable"]):>9s}')

    print('\n=== Parent dies within 10 years of the ₩500M gift: the gift is added back to the PARENT\'s estate (art. 13) ===')
    for parent_estate in (1000 * M, 2000 * M, 5000 * M):
        base_case = inheritance_tax(parent_estate, net_financial_assets=parent_estate * 0.3, spouse_inherits=parent_estate * 0.3)
        with_add = inheritance_tax(parent_estate, net_financial_assets=parent_estate * 0.3, spouse_inherits=parent_estate * 0.3,
                                   added_back_gifts=500 * M, gift_tax_credit=first['computed'])
        print(f'  parent estate {won(parent_estate):>10s}: tax without add-back {won(base_case["payable"]):>9s}; '
              f'with ₩500M gift added back (credit ₩80M) {won(with_add["payable"]):>9s}')
    print('  (illustrative: other heirs bear part; the art. 28 credit is capped; spouse share assumed 30%)')
