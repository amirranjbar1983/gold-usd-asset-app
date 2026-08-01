import streamlit as st
import pandas as pd
from datetime import date
from scraper import get_prices
from storage import load_history, save_snapshot

st.set_page_config(page_title='محاسبه دارایی طلا و دلار', page_icon='💰', layout='wide')
st.markdown("""<style>
html,body,[class*="css"] {direction: rtl; text-align: right;}
</style>""", unsafe_allow_html=True)
st.title('💰 محاسبه دارایی طلا و دلار')
st.caption('قیمت‌ها از TGJU دریافت می‌شوند. واحد طلا: گرم طلای ۱۸ عیار | واحد ارز: دلار آمریکا | خروجی: ریال')

@st.cache_data(ttl=300)
def prices():
    return get_prices()

try:
    p=prices()
    st.success(f"آخرین دریافت قیمت: {p['updated_at']}")
except Exception as e:
    st.error(f'دریافت قیمت از TGJU ناموفق بود: {e}')
    st.info('اتصال اینترنت، تغییر ساختار سایت یا محدودیت دسترسی را بررسی کنید.')
    st.stop()

c1,c2=st.columns(2)
with c1:
    gold_qty=st.number_input('مقدار طلای موجود (گرم)', min_value=0.0, value=0.0, step=0.01, format='%.4f')
    st.metric('قیمت هر گرم طلای ۱۸ عیار', f"{p['gold']:,.0f} ریال")
with c2:
    usd_qty=st.number_input('مقدار دلار موجود', min_value=0.0, value=0.0, step=1.0, format='%.2f')
    st.metric('قیمت هر دلار', f"{p['usd']:,.0f} ریال")

gold_value=gold_qty*p['gold']; usd_value=usd_qty*p['usd']; total=gold_value+usd_value
st.divider(); st.subheader('ارزش دارایی شما به ریال')
a,b,c=st.columns(3)
a.metric('ارزش طلا', f'{gold_value:,.0f} ریال')
b.metric('ارزش دلار', f'{usd_value:,.0f} ریال')
c.metric('دارایی کل', f'{total:,.0f} ریال')

if st.button('ذخیرهٔ وضعیت امروز در تاریخچه', type='primary'):
    save_snapshot(gold_qty, usd_qty, p['gold'], p['usd'])
    st.cache_data.clear(); st.success('وضعیت امروز ذخیره شد.')

st.divider(); st.subheader('نمودار رشد و کاهش دارایی')
h=load_history()
if h.empty:
    st.info('برای نمایش نمودار، حداقل یک وضعیت را ذخیره کنید. برای تحلیل بازه‌ای، وضعیت دارایی را در روزهای مختلف ذخیره کنید.')
else:
    h['date']=pd.to_datetime(h['date']).dt.date
    q1,q2=st.columns(2)
    start=q1.date_input('از تاریخ', value=h['date'].min(), min_value=h['date'].min(), max_value=h['date'].max())
    end=q2.date_input('تا تاریخ', value=h['date'].max(), min_value=h['date'].min(), max_value=h['date'].max())
    f=h[(h.date>=start)&(h.date<=end)].copy()
    if f.empty: st.warning('در این بازه داده‌ای وجود ندارد.')
    else:
        f=f.set_index('date')
        st.line_chart(f[['gold_value','usd_value','total_value']].rename(columns={'gold_value':'طلا','usd_value':'دلار','total_value':'تجمیعی'}))
        first=f.iloc[0]; last=f.iloc[-1]
        x,y,z=st.columns(3)
        x.metric('تغییر طلا', f"{last.gold_value-first.gold_value:,.0f} ریال", f"{(last.gold_value/first.gold_value-1)*100:.2f}%" if first.gold_value else None)
        y.metric('تغییر دلار', f"{last.usd_value-first.usd_value:,.0f} ریال", f"{(last.usd_value/first.usd_value-1)*100:.2f}%" if first.usd_value else None)
        z.metric('تغییر تجمیعی', f"{last.total_value-first.total_value:,.0f} ریال", f"{(last.total_value/first.total_value-1)*100:.2f}%" if first.total_value else None)
        st.dataframe(f.reset_index(), use_container_width=True)
