
import streamlit as st
from streamlit_autorefresh import st_autorefresh
from api import get_currency_rate,get_crypto_prices
from ui import show_header,show_metrics,show_currency_section,show_crypto_section,show_footer
from charts import currency_chart,crypto_price_chart,crypto_table
from utils import load_css,dashboard_title,get_current_time

st.set_page_config(page_title="Currency & Crypto Dashboard",page_icon="💰",layout="wide")
st_autorefresh(interval=30000,key="refresh")
load_css()

st.sidebar.title("⚙️ Dashboard Settings")
base=st.sidebar.selectbox("Base Currency",["USD","EUR","GBP","INR"],0)
target=st.sidebar.selectbox("Target Currency",["INR","USD","EUR","GBP","JPY","AUD","CAD"],0)

rate=get_currency_rate(base,target)
crypto=get_crypto_prices()

show_header()
dashboard_title()
show_metrics(rate,base,target,crypto)

left,right=st.columns([2,1])

with left:
    show_currency_section(rate,base,target)
    if rate:
        st.plotly_chart(currency_chart(base,target,rate),use_container_width=True)

with right:
    st.subheader("🕒 Last Updated")
    st.success(get_current_time())
    st.subheader("📋 Quick Info")
    st.write(f"Base Currency: **{base}**")
    st.write(f"Target Currency: **{target}**")

show_crypto_section(crypto)

st.subheader("📊 Cryptocurrency Prices")
st.plotly_chart(crypto_price_chart(crypto),use_container_width=True)

st.subheader("📋 Live Crypto Table")
st.dataframe(crypto_table(crypto),use_container_width=True,hide_index=True)

show_footer()
