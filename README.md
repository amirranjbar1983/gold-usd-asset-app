# اپلیکیشن محاسبه دارایی طلا و دلار

## اجرا
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

قیمت دلار از صفحه `price_dollar_rl` و قیمت گرم طلای ۱۸ عیار از صفحه `geram18` در TGJU خوانده می‌شود. چون ساختار سایت ممکن است تغییر کند، در صورت خطای دریافت باید selectorهای فایل `scraper.py` به‌روزرسانی شوند.

تاریخچه در فایل `history.csv` کنار برنامه ذخیره می‌شود؛ برای نمودار بازه‌ای، برنامه را در روزهای مختلف باز کرده و «ذخیره وضعیت امروز» را بزنید.
