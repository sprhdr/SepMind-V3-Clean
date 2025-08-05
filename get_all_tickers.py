import yfinance as yf
import pandas as pd

# S&P 500
sp500 = pd.read_html("https://en.wikipedia.org/wiki/List_of_S%26P_500_companies")[0]
sp500_tickers = sp500['Symbol'].tolist()

# Dow Jones
dow = pd.read_html("https://en.wikipedia.org/wiki/Dow_Jones_Industrial_Average")[1]
dow_tickers = dow['Symbol'].tolist()

# Nasdaq 100
nasdaq = pd.read_html("https://en.wikipedia.org/wiki/NASDAQ-100")[4]
nasdaq_tickers = nasdaq['Ticker'].tolist()

# DAX (آلمان)
dax = pd.read_html("https://en.wikipedia.org/wiki/DAX")[2]
dax_tickers = [t + ".DE" for t in dax['Ticker symbol'].tolist()]

# ترکیب همه
all_tickers = list(set(sp500_tickers + dow_tickers + nasdaq_tickers + dax_tickers))

# ذخیره در فایل
with open("tickers.txt", "w") as f:
    for t in all_tickers:
        f.write(t + "\n")

print(f"✅ Saved {len(all_tickers)} tickers to tickers.txt")
