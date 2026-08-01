from pathlib import Path
import pandas as pd
from datetime import date
FILE=Path('history.csv')
COLS=['date','gold_qty','usd_qty','gold_price','usd_price','gold_value','usd_value','total_value']
def load_history():
    if not FILE.exists(): return pd.DataFrame(columns=COLS)
    return pd.read_csv(FILE)
def save_snapshot(gold_qty,usd_qty,gold_price,usd_price):
    h=load_history(); d=str(date.today())
    row=pd.DataFrame([{'date':d,'gold_qty':gold_qty,'usd_qty':usd_qty,'gold_price':gold_price,'usd_price':usd_price,'gold_value':gold_qty*gold_price,'usd_value':usd_qty*usd_price,'total_value':gold_qty*gold_price+usd_qty*usd_price}])
    h=h[h.date.astype(str)!=d]; pd.concat([h,row],ignore_index=True).to_csv(FILE,index=False)
