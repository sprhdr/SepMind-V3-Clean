import yfinance as yf
import pandas as pd
import os
from datetime import datetime
from tickers import get_tickers

def fetch_stock_data(ticker, start_date="2005-01-01", end_date=None):
    if end_date is None:
        end_date = datetime.today().strftime('%Y-%m-%d')
    
    data = yf.download(ticker, start=start_date, end=end_date)

    if data.empty:
        print(f"❌ No data for {ticker}")
        return None
    
    return data

if __name__ == "__main__":
    tickers = get_tickers()
    os.makedirs("data", exist_ok=True)

    for ticker in tickers:
        df = fetch_stock_data(ticker)
        if df is not None:
            df.to_csv(f"data/{ticker}.csv")
            print(f"✅ Saved: data/{ticker}.csv")
