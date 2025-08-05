import pandas as pd
import numpy as np
import joblib

# مدل آموزش‌دیده رو لود کن
model = joblib.load("models/xgb_model.pkl")

# داده‌ها رو بخون
df = pd.read_csv("data/processed_dataset.csv")

# جدا کردن فیچرها از خروجی
X = df.drop(['Return'], axis=1)
y = df['Return']

# حذف ستون‌های غیرعددی (مثلاً index یا Ticker اگه باشن)
X = X.select_dtypes(include=[np.number])

# پیش‌بینی
preds = model.predict(X)

# ذخیره خروجی در فایل CSV
df_preds = pd.DataFrame({'Prediction': preds})
df_preds.to_csv("data/xgb_predictions.csv", index=False)

print("✅ فایل data/xgb_predictions.csv ذخیره شد.")
