import pandas as pd
import os
from tickers import get_tickers

def load_all_data(data_dir="data"):
    tickers = get_tickers()
    all_data = {}

    for ticker in tickers:
        file_path = os.path.join(data_dir, f"{ticker}.csv")
        if os.path.exists(file_path):
            df = pd.read_csv(file_path)
            if 'Date' in df.columns:
                df['Date'] = pd.to_datetime(df['Date'])
                df = df.sort_values('Date')
                df = df.dropna()
                all_data[ticker] = df
            else:
                print(f"❗ فایل {ticker}.csv فاقد ستون 'Date' است.")
        else:
            print(f"❗ فایل {ticker}.csv وجود ندارد.")
    
    return all_data
