import streamlit as st
from utils.market_data import get_index_price

st.set_page_config(
    page_title="Market Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Market Dashboard")

nifty = get_index_price("^NSEI")
bank = get_index_price("^NSEBANK")
sensex = get_index_price("^BSESN")

c1, c2, c3 = st.columns(3)

with c1:
    if nifty:
        st.metric(
            "NIFTY 50",
            nifty["price"],
            f'{nifty["change"]} ({nifty["pct"]}%)'
        )

with c2:
    if bank:
        st.metric(
            "BANK NIFTY",
            bank["price"],
            f'{bank["change"]} ({bank["pct"]}%)'
        )

with c3:
    if sensex:
        st.metric(
            "SENSEX",
            sensex["price"],
            f'{sensex["change"]} ({sensex["pct"]}%)'
        )

st.divider()

st.success("Live market data loaded successfully.")