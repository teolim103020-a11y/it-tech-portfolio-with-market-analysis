"""Cached fetchers for original/official data. Every download is saved under data/ and never re-fetched.
Each cached file gets a sidecar .meta.json with the URL and the UTC fetch time, so every number can cite source + date.
"""
import json, os, time, datetime, urllib.request, urllib.parse, gzip, io

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')
SEC_UA = 'PersonalResearch research@example.com'  # generic contact, never the user's details
WEB_UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
_last = {}


def _throttle(host, min_gap):
    """Cross-process throttle per host (several agents share this machine and its IP)."""
    import fcntl
    if min_gap <= 0:
        return
    lock = f'/tmp/fetch_throttle_{host}.lock'
    with open(lock, 'a+') as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        f.seek(0)
        try:
            last = float(f.read() or 0)
        except ValueError:
            last = 0
        gap = time.time() - last
        if gap < min_gap:
            time.sleep(min_gap - gap)
        f.seek(0); f.truncate(); f.write(str(time.time())); f.flush()
        fcntl.flock(f, fcntl.LOCK_UN)


def _get(url, ua, min_gap=0.0, timeout=60, tries=6):
    """Fetch with curl (it handles the agent proxy reliably). Raises on HTTP errors."""
    import subprocess
    host = urllib.parse.urlparse(url).netloc
    last = None
    for k in range(tries):
        _throttle(host, min_gap)
        cmd = ['curl', '-sS', '-L', '--http1.1', '--compressed', '-m', str(timeout), '-A', ua, '-w', '\n__HTTP__%{http_code}', url]
        if ua != SEC_UA:
            cmd[1:1] = ['-H', 'Accept: */*']
        r = subprocess.run(cmd, capture_output=True)
        out = r.stdout
        i = out.rfind(b'\n__HTTP__')
        code = int(out[i + 9:]) if i >= 0 and out[i + 9:].strip().isdigit() else 0
        body = out[:i] if i >= 0 else out
        if code == 200:
            return body
        last = f'HTTP {code} {r.stderr.decode()[:200]}'
        if code in (400, 404):
            break
        if code == 429:  # rate limited: back off hard, and alternate Yahoo hosts
            time.sleep(20 * (k + 1))
            if 'query1.finance.yahoo.com' in url:
                url = url.replace('query1.', 'query2.')
            elif 'query2.finance.yahoo.com' in url:
                url = url.replace('query2.', 'query1.')
            continue
        time.sleep(2 * (k + 1))
    raise urllib.error.HTTPError(url, code or 599, last, None, None)


def cached(path, url, ua=WEB_UA, min_gap=0.0, binary=False, timeout=60):
    """Return content at url, cached at data/<path>. Writes <path>.meta.json with url and fetch time."""
    full = os.path.join(DATA, path)
    if os.path.exists(full):
        with open(full, 'rb') as f:
            b = f.read()
        return b if binary else b.decode('utf-8', 'replace')
    os.makedirs(os.path.dirname(full), exist_ok=True)
    b = _get(url, ua, min_gap=min_gap, timeout=timeout)
    with open(full, 'wb') as f:
        f.write(b)
    with open(full + '.meta.json', 'w') as f:
        json.dump({'url': url, 'fetched_utc': datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')}, f)
    return b if binary else b.decode('utf-8', 'replace')


def meta(path):
    try:
        with open(os.path.join(DATA, path) + '.meta.json') as f:
            return json.load(f)
    except Exception:
        return {}

# ---------------- SEC EDGAR ----------------

def sec_tickers():
    return json.loads(cached('sec/company_tickers.json', 'https://www.sec.gov/files/company_tickers.json', SEC_UA, 0.15))


def cik_of(ticker):
    t = ticker.upper()
    for v in sec_tickers().values():
        if v['ticker'].upper() == t:
            return int(v['cik_str'])
    return None


def sec_facts(cik):
    cik = int(cik)
    return json.loads(cached(f'sec/facts/CIK{cik:010d}.json', f'https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json', SEC_UA, 0.15, timeout=120))


def sec_subs(cik):
    cik = int(cik)
    return json.loads(cached(f'sec/subs/CIK{cik:010d}.json', f'https://data.sec.gov/submissions/CIK{cik:010d}.json', SEC_UA, 0.15))


def sec_doc(cik, accession, doc):
    """A filing document from the EDGAR archive."""
    acc = accession.replace('-', '')
    url = f'https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc}/{doc}'
    return cached(f'sec/docs/{int(cik)}/{acc}/{doc}', url, SEC_UA, 0.15, timeout=120), url


def sec_frame(concept, unit, period, taxonomy='us-gaap'):
    url = f'https://data.sec.gov/api/xbrl/frames/{taxonomy}/{concept}/{unit}/{period}.json'
    try:
        return json.loads(cached(f'sec/frames/{taxonomy}_{concept}_{unit.replace("/", "-")}_{period}.json', url, SEC_UA, 0.15, timeout=120))
    except urllib.error.HTTPError:
        return None

# ---------------- Yahoo price history ----------------

def yahoo_chart(symbol, interval='1mo', rng='max', tag=None):
    """Raw Yahoo v8 chart JSON (includes adjusted close and dividends/splits events)."""
    s = urllib.parse.quote(symbol)
    url = f'https://query1.finance.yahoo.com/v8/finance/chart/{s}?range={rng}&interval={interval}&events=div%2Csplits&includeAdjustedClose=true'
    name = (tag or symbol).replace('^', '_').replace('=', '_').replace('/', '_')
    return json.loads(cached(f'prices/{name}_{interval}_{rng}.json', url, 'Mozilla/5.0', 0.8))


def yahoo_series(symbol, interval='1mo', rng='max'):
    """List of (date 'YYYY-MM-DD', close, adjclose) from Yahoo."""
    j = yahoo_chart(symbol, interval, rng)
    r = j['chart']['result'][0]
    ts = r.get('timestamp') or []
    q = r['indicators']['quote'][0]
    adj = (r['indicators'].get('adjclose') or [{}])[0].get('adjclose') or q['close']
    out = []
    for t, c, a in zip(ts, q['close'], adj):
        if c is None or a is None:
            continue
        out.append((datetime.datetime.utcfromtimestamp(t).strftime('%Y-%m-%d'), c, a))
    return out, r.get('meta', {})

# ---------------- FRED ----------------

def fred(series):
    """List of (date, value) from FRED's CSV endpoint; missing values dropped."""
    txt = cached(f'fx/fred_{series}.csv', f'https://fred.stlouisfed.org/graph/fredgraph.csv?id={series}', 'curl/8.5.0', 0.5, timeout=180)
    out = []
    for line in txt.strip().splitlines()[1:]:
        d, v = line.split(',')[:2]
        try:
            out.append((d, float(v)))
        except ValueError:
            pass
    return out


if __name__ == '__main__':
    print(cik_of('NVDA'), len(sec_tickers()))
