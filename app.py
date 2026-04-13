import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go

st.title("📉 StockSense - Stock Analyzer")

# Input
stock = st.text_input("Enter Stock Symbol", "AAPL")

# Download data
data = yf.download(stock, start="2020-01-01", end="2024-01-01")

# 🔥 IMPORTANT FIX
if isinstance(data.columns, pd.MultiIndex):
    data.columns = data.columns.get_level_values(0)

# Check if data exists
if data.empty:
    st.error("No data found. Try another stock.")
else:
    st.subheader("Stock Data")
    st.write(data.tail())

    # ✅ Candlestick Chart
    st.subheader("Candlestick Chart")

    fig = go.Figure(data=[go.Candlestick(
        x=data.index,
        open=data['Open'],
        high=data['High'],
        low=data['Low'],
        close=data['Close']
    )])

    fig.update_layout(xaxis_rangeslider_visible=False)

    st.plotly_chart(fig)

    # ✅ Moving Averages
    st.subheader("Moving Averages")

    data['MA50'] = data['Close'].rolling(50).mean()
    data['MA200'] = data['Close'].rolling(200).mean()

    st.line_chart(data[['Close', 'MA50', 'MA200']])