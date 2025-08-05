import pandas as pd

# خواندن فایل
df = pd.read_csv("combined_data.csv")

# تبدیل ستون Close به عدد (float) اطمینان از نبود داده‌ی متنی
df['Close'] = pd.to_numeric(df['Close'], errors='coerce')

# حذف ردیف‌هایی که Close عددی نیست (NaN شده)
df = df.dropna(subset=['Close'])

# تبدیل Date به فرمت datetime و بعد به string (برای گروه‌بندی)
df['Date'] = pd.to_datetime(df['Date']).dt.strftime('%Y-%m-%d')

# ساخت pivot table: تاریخ‌ها به عنوان ایندکس، نمادها به عنوان ستون، و Close به عنوان مقدار
pivot_df = df.pivot_table(values='Close', index='Date', columns='Ticker')

# حذف ردیف‌های ناقص
pivot_df.dropna(inplace=True)

# محاسبه ماتریس همبستگی
correlation_matrix = pivot_df.corr()

# نمایش
print("✅ Correlation Matrix:")
print(correlation_matrix)
