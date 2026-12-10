import sqlite3, time, requests, concurrent.futures, argparse
from pathlib import Path
from datetime import datetime, timezone
ROOT=Path(__file__).parent
DB=ROOT/'monitor.db'
SITES=['https://'+s for s in ['www.google.com','www.bing.com','www.wikipedia.org','www.python.org','github.com','www.microsoft.com','www.apple.com','www.mozilla.org','www.w3.org','www.bbc.com','www.nasa.gov','www.cloudflare.com','www.stackoverflow.com','www.w3schools.com','www.gnu.org']]
def connect():
    c=sqlite3.connect(DB,timeout=30)
    c.execute('CREATE TABLE IF NOT EXISTS checks (id INTEGER PRIMARY KEY, url TEXT, checked_at TEXT, status_code INTEGER, response_ms REAL, state TEXT, error TEXT)')
    return c

def check(url):
    stamp=datetime.now(timezone.utc).isoformat(); start=time.perf_counter(); code=None; error=''
    try:
        with requests.get(url,timeout=(5,10),stream=True,headers={'User-Agent':'EducationalWebsiteMonitor/1.0'},allow_redirects=True) as r:
            code=r.status_code
            state='UP' if 200<=code<300 else 'RESTRICTED' if code in (401,403,429) else 'ERROR'
    except requests.RequestException as e:
        state='UNREACHABLE'; error=type(e).__name__
    return (url,stamp,code,round((time.perf_counter()-start)*1000,2),state,error)

def cycle():
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool: rows=list(pool.map(check,SITES))
    with connect() as c: c.executemany('INSERT INTO checks(url,checked_at,status_code,response_ms,state,error) VALUES(?,?,?,?,?,?)',rows)
    return rows

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--once',action='store_true'); a=p.parse_args()
    while True:
        start=time.monotonic(); print('Collected',len(cycle()),'checks',flush=True)
        if a.once: break
        time.sleep(max(0,300-(time.monotonic()-start)))
