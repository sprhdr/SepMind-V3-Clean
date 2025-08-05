import pandas as pd
from utils.preprocessing import load_all_data
from utils.feature_engineering import add_features

# Load raw data
data = load_all_data()

# Prepare processed dataset
processed_data = []

for ticker, df in data.items():
    df.columns = ['Ticker', 'Close', 'High', 'Low', 'Open', 'Volume']
    df = add_features(df)
    df['Ticker'] = ticker
    processed_data.append(df)

# Concatenate all
final_df = pd.concat(processed_data)
final_df.reset_index(inplace=True)
final_df.to_csv("data/processed_dataset.csv", index=False)

print("✅ Dataset آماده‌سازی شد و ذخیره شد در data/processed_dataset.csv")
