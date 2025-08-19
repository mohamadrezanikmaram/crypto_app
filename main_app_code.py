#add libaries
import streamlit as st
import yfinance as yf
import plotly.graph_objects as go
import pandas as pd

st.title("Crypto App")

#dictionary of crypto and  their symbol
symbols = {
    "BTC": "BTC-USD",
    "ETH": "ETH-USD",
    "GOLD": "GC=F",
    "OIL": "CL=F"
}

#combo box and select items
crypto = st.selectbox("Crypto", list(symbols.keys()))
#range of dates
start_date = st.date_input("Start date")
end_date = st.date_input("End date")

#create a general variable for df
if "df" not in st.session_state:
    st.session_state.df = None


# st.session_state is a special dictionary in Streamlit
# It stores variables like 'df' so that they keep their values 
# even when the page is reloaded or rerun


# downloading datas 
if st.button("Get Data"):
    st.session_state.df = yf.download(symbols[crypto], start=start_date, end=end_date)
    st.session_state.df['Date'] = st.session_state.df.index
    st.success("Data loaded!")
    st.write(st.session_state.df)

    # saving datas
if st.button("Save Data"):
    st.session_state.df.to_csv(f"{crypto}.csv")
    st.success(f"Saved {crypto}.csv")

    # ploting
if st.button("Plot"):
    fig = go.Figure(data=[go.Candlestick(
        x=st.session_state.df['Date'],
        open=st.session_state.df['Open'],
        high=st.session_state.df['High'],
        low=st.session_state.df['Low'],
        close=st.session_state.df['Close']
    )])
    st.plotly_chart(fig)


#write "streamlit run file_name" for executing