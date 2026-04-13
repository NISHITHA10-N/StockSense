#!/usr/bin/env python
# coding: utf-8

# In[23]:


get_ipython().system('pip install yfinance pandas numpy matplotlib plotly scikit-learn')


# In[24]:


import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split


# In[25]:


stock = "AAPL"

data = yf.download(stock, start="2020-01-01", end="2024-01-01")

# FIX: Flatten multi-level columns
if isinstance(data.columns, pd.MultiIndex):
    data.columns = data.columns.get_level_values(0)

data.head()


# In[26]:


data.isnull().sum()
data.describe()


# In[27]:


plt.figure(figsize=(12,6))
plt.plot(data['Close'])
plt.title("Closing Price Trend")
plt.xlabel("Date")
plt.ylabel("Price")
plt.show()


# In[28]:


fig = go.Figure(data=[go.Candlestick(
    x=data.index,
    open=data['Open'],
    high=data['High'],
    low=data['Low'],
    close=data['Close']
)])

fig.update_layout(title="Candlestick Chart", xaxis_title="Date", yaxis_title="Price")
fig.show()


# In[29]:


data['MA50'] = data['Close'].rolling(50).mean()
data['MA200'] = data['Close'].rolling(200).mean()


# In[30]:


fig = go.Figure(data=[go.Candlestick(
    x=data.index,
    open=data['Open'],
    high=data['High'],
    low=data['Low'],
    close=data['Close']
)])

fig.update_layout(xaxis_rangeslider_visible=False)

fig.show()


# In[31]:


data['Daily Return'] = data['Close'].pct_change()

plt.figure(figsize=(10,5))
plt.plot(data['Daily Return'])
plt.title("Daily Returns")
plt.show()


# In[32]:


volatility = data['Daily Return'].std()
print("Volatility:", volatility)


# In[33]:


data['Prediction'] = data['Close'].shift(-30)

X = np.array(data[['Close']][:-30])
y = np.array(data['Prediction'][:-30])


# In[34]:


X = data[['Close']][:-30]
y = data['Prediction'][:-30]


# In[35]:


predictions = model.predict(X_test)


# In[36]:


plt.figure(figsize=(10,5))
plt.plot(y_test, label="Actual")
plt.plot(predictions, label="Predicted")
plt.legend()
plt.title("Stock Price Prediction")
plt.show()


# In[37]:


future_days = 30
last_prices = data[['Close']].tail(future_days)

future_predictions = model.predict(last_prices)

print(future_predictions)


# In[38]:


if data['MA50'].iloc[-1] > data['MA200'].iloc[-1]:
    print("📈 Uptrend detected → Possible BUY signal")
else:
    print("📉 Downtrend detected → Possible SELL signal")


# In[39]:


pip install streamlit


# In[ ]:





# In[ ]:




