import streamlit as st
import yfinance as yf


def stock_lookup():

    st.title("🔍 Stock Lookup")

    symbol = st.text_input(
        "Enter NSE Stock Symbol",
        value="RELIANCE.NS"
    )

    if st.button("Get Stock Data"):

        try:

            ticker = yf.Ticker(symbol)
            info = ticker.info
            #st.write(info)
            st.success("Stock data loaded successfully.")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Current Price", info.get("currentPrice"))
                st.metric("Previous Close", info.get("previousClose"))
                st.metric("Open", info.get("open"))

            with col2:
                st.metric("Day High", info.get("dayHigh"))
                st.metric("Day Low", info.get("dayLow"))
                st.metric("Volume", info.get("volume"))

            st.divider()

            st.subheader("🏢 Company Information")

            col3, col4 = st.columns(2)

            with col3:
                st.write("Company Name:", info.get("longName","N/A"))
                st.write("Sector:", info.get("sector","N/A"))
                st.write("Industry:", info.get("industry","N/A"))

                market_cap = info.get("marketCap")
                if market_cap:
                    st.write(
                    "Market Cap:",
                    f"{market_cap:,}") 
                else:
                    st.write("Market Cap: N/A")

            with col4:
                st.write("P/E Ratio:", info.get("trailingPE","N/A"))
                st.write("EPS:", info.get("trailingEps","N/A"))
                st.write("52 Week High:", info.get("fiftyTwoWeekHigh","N/A"))
                st.write("52 Week Low:", info.get("fiftyTwoWeekLow","N/A"))

        except Exception as e:
            st.error(f"Error: {e}")