import requests,re
from bs4 import BeautifulSoup
from datetime import datetime
HEADERS={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36'}
URLS={'gold':'https://www.tgju.org/profile/geram18','usd':'https://www.tgju.org/profile/price_dollar_rl'}
def num(x):
    x=x.replace(',','').replace('٬','').replace('،','').replace('٫','.').replace('−','-')
    return float(re.sub(r'[^0-9.-]','',x))
def get_one(url):
    r=requests.get(url,headers=HEADERS,timeout=20); r.raise_for_status(); s=BeautifulSoup(r.text,'html.parser')
    candidates=[]
    for sel in ['.value','[data-field="price"]','.price','.nf']:
        for e in s.select(sel):
            t=e.get_text(' ',strip=True)
            if re.search(r'\d',t): candidates.append(t)
    # TGJU commonly exposes the current value in a table with id l-price
    for sel in ['#l-price','.data-table .value','tr[data-field="price"] td']:
        e=s.select_one(sel)
        if e and re.search(r'\d',e.get_text()): candidates.insert(0,e.get_text(' ',strip=True))
    for t in candidates:
        try:
            v=num(t)
            if v>100: return v
        except: pass
    raise RuntimeError(f'قیمت در صفحه پیدا نشد: {url}')
def get_prices():
    return {'gold':get_one(URLS['gold']),'usd':get_one(URLS['usd']),'updated_at':datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
