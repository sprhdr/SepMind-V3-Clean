import pandas as pd
import os
from tickers import get_tickers

def load_all_data(data_dir="data"):
    tickers = get_tickers()
    all_data = {}

    for ticker in tickers:
        file_path = os.path.join(data_dir, f"{ticker}.csv")
        if os.path.exists(file_path):
            try:
                df = pd.read_csv(file_path, skiprows=2)  # ← اینجا ردیف سوم میشه header
                if 'Date' not in df.columns:
                    df.insert(0, 'Date', pd.read_csv(file_path, skiprows=3, usecols=[0], header=None).squeeze())  # ستون اول رو جداگانه بگیر
                df['Date'] = pd.to_datetime(df['Date'])
                df = df.sort_values('Date')
                df = df.dropna()
                all_data[ticker] = df
            except Exception as e:
                print(f"⛔ خطا در خواندن {ticker}.csv: {e}")
        else:
            print(f"❗ فایل {ticker}.csv وجود ندارد.")
    
    return all_data
