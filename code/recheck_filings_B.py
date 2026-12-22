import os, sys, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fetch import *
T=['GOOGL','LLY','CEG','VST','ISRG','RKLB','V','MA','MSFT','AMZN','META','ORCL']
def txt(h):
    h=re.sub(r'(?s)<(script|style).*?</\1>','',h)
    h=re.sub(r'<[^>]+>',' ',h); h=html.unescape(h)
    return re.sub(r'\s+',' ',h)
def recent(t, forms=('10-Q','10-K','8-K'), n=40):
    c=cik_of(t); r=sec_subs(c)['filings']['recent']
    rows=[dict(form=r['form'][i],date=r['filingDate'][i],acc=r['accessionNumber'][i],doc=r['primaryDocument'][i],items=r['items'][i]) for i in range(len(r['form']))]
    return c,[x for x in rows if x['form'] in forms][:n]
def get(t,row):
    c=cik_of(t); h,u=sec_doc(c,row['acc'],row['doc']); return txt(h),u
def grep(s,pat,w=200,maxn=5):
    for m in list(re.finditer(pat,s))[:maxn]:
        print('...',s[max(0,m.start()-w):m.end()+w],'\n')
if __name__=='__main__':
    for t in T:
        c,rows=recent(t,('10-Q','10-K'),4)
        print(t,c)
        for r in rows: print('  ',r['form'],r['date'],r['acc'],r['doc'])


# ---- price section (run: python3 recheck_filings_B.py prices) ----
SHARES = {  # latest 10-Q/10-K cover, shares outstanding (see filings_B.md)
 'LLY': 940_745_031,            # 10-Q filed 2026-10-29, as of 2026-10-26
 'ISRG': 346_643_718,           # 10-Q filed 2026-10-21, as of 2026-10-15
 'RKLB': 632_020_915,           # 10-Q filed 2026-11-09, as of 2026-11-04
 'V': 1_867_000_000,            # 10-K filed 2026-11-05, Note 15 as-converted class A, 30 Sep 2026 (class A alone 1,724,473,215 at 2026-10-29)
 'MA': 864_657_109 + 6_519_005, # 10-Q filed 2026-10-29, class A + B as of 2026-10-26
}
def prices():
    for sym in ['LLY','CEG','VST','ISRG','RKLB','V','MA']:
        try: ser,m=yahoo_series(sym,'1d','2y')
        except Exception as e: print(sym,'ERR',e); continue
        d={x[0]:x for x in ser}
        def at(date):
            ks=[k for k in sorted(d) if k<=date]; return d[ks[-1]]
        last=ser[-1]; e25=at('2025-12-31'); j2=at('2026-01-02'); h1=at('2026-06-30')
        print(sym,'last',last[0],round(last[1],2),'| 2025-12-31',e25[0],round(e25[1],2),'| 2026-01-02',j2[0],round(j2[1],2),'| 2026-06-30',h1[0],round(h1[1],2))
        print('   YTD %.1f%%  H1 %.1f%%  H1->now %.1f%%  (close, unadjusted)'%((last[1]/e25[1]-1)*100,(h1[1]/e25[1]-1)*100,(last[1]/h1[1]-1)*100))
        if sym in SHARES:
            print('   mktcap now $%.1fbn; at 2026-01-02 (current shares) $%.1fbn'%(last[1]*SHARES[sym]/1e9, j2[1]*SHARES[sym]/1e9))
if len(sys.argv)>1 and sys.argv[1]=='prices': prices()
