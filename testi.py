import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go

st.title("Crypto App")

symbols = {
    "BTC": "BTC-USD",
    "ETH": "ETH-USD",
    "GOLD": "GC=F",
    "OIL": "CL=F"
}

crypto = st.selectbox("Crypto", list(symbols.keys()))
start_date = st.date_input("Start date")
end_date = st.date_input("End date")


if st.button("Get Data"):
    df = yf.download(symbols[crypto], start=start_date, end=end_date)
    df['Date'] = df.index
    st.session_state= df  
    st.success("Data loaded successfully!")

# if data exist 
if st.session_state is not None:
    st.write(st.session_state)

    if st.button("Save Data"):
        st.session_state.to_csv(f"{crypto}.csv")
        st.success(f"Saved as {crypto}.csv")

#plotly candles
    if st.button("Plot"):
        fig = go.Figure(data=[go.Candlestick(
            x=st.session_state['Date'],
            open=st.session_state['Open'],
            high=st.session_state['High'],
            low=st.session_state['Low'],
            close=st.session_state['Close']
        )])
        st.plotly_chart(fig)
