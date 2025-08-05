import yfinance as yf
import pandas as pd

# ۱. خواندن لیست تیکرها
with open("tickers.txt") as f:
    tickers = [t.strip() for t in f if t.strip()]

start = "2020-01-01"
end = "2023-01-01"
records = []

for ticker in tickers:
    print("Downloading", ticker)
    d = yf.download(ticker, start=start, end=end)
    if d is None or d.empty:
        print("⚠️ No data for", ticker)
        continue
    d = d.reset_index()
    d["Ticker"] = ticker
    records.append(d)

df = pd.concat(records, ignore_index=True)
df.to_csv("combined_data.csv", index=False)
print("✅ combined_data.csv saved", df.shape, "rows")
