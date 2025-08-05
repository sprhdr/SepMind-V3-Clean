import yfinance as yf
import pandas as pd

tickers = ["AAPL", "MSFT", "GOOG"]
all_data = []

for ticker in tickers:
    data = yf.download(ticker, start="2020-01-01", end="2023-01-01")
    data["Ticker"] = ticker
    data["Date"] = data.index
    all_data.append(data.reset_index(drop=True))

# ترکیب همه دیتاها
combined_df = pd.concat(all_data, axis=0)

# ذخیره در فایل CSV
combined_df.to_csv("combined_data.csv", index=False)

print("✅ Combined shape:", combined_df.shape)
