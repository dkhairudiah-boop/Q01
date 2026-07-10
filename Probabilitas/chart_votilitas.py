
import pandas as pd
import numpy as np
import mplfinance as mpf

# Data simulasi harga saham XYZ selama 60 hari
np.random.seed(42)
dates = pd.date_range('2026-01-01', periods=60)
prices = 100 + np.cumsum(np.random.normal(0, 1, 60))
df = pd.DataFrame({'Date': dates, 'Close': prices})
df['Open'] = df['Close'] + np.random.normal(0, 0.5, 60)
df['High'] = df[['Open', 'Close']].max(axis=1) + np.random.uniform(0.5, 1.5, 60)
df['Low'] = df[['Open', 'Close']].min(axis=1) - np.random.uniform(0.5, 1.5, 60)
df.set_index('Date', inplace=True)

# Hitung Bollinger Bands
window = 20
df['MA'] = df['Close'].rolling(window).mean()
df['STD'] = df['Close'].rolling(window).std()
df['Upper'] = df['MA'] + (df['STD'] * 2)
df['Lower'] = df['MA'] - (df['STD'] * 2)

# Plot candlestick + Bollinger Bands
apds = [
    mpf.make_addplot(df['Upper'], color='orange'),
    mpf.make_addplot(df['Lower'], color='orange'),
    mpf.make_addplot(df['MA'], color='white')
]

mpf.plot(df, type='candle', style='nightclouds', addplot=apds,
         title='Analisis Volatilitas Saham XYZ',
         ylabel='Harga', volume=False)