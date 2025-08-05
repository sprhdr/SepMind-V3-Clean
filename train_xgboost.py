import pandas as pd
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
import joblib
import numpy as np

# بارگذاری داده‌ها
df = pd.read_csv("data/processed_dataset.csv")

# فقط ستون‌های عددی و حذف NaN یا inf
df = df.replace([np.inf, -np.inf], np.nan).dropna()
df = df.select_dtypes(include=["float64", "int64"])

# انتخاب ستون هدف
target_column = "Return"
if target_column not in df.columns:
    raise ValueError(f"ستون '{target_column}' در داده‌ها نیست.")

X = df.drop(target_column, axis=1)
y = df[target_column]

# تقسیم داده‌ها
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# ساخت مدل
model = xgb.XGBRegressor(objective="reg:squarederror", n_estimators=100, learning_rate=0.1, max_depth=3)

# آموزش مدل
model.fit(X_train, y_train)

# پیش‌بینی
y_pred = model.predict(X_test)

# محاسبه RMSE
rmse = mean_squared_error(y_test, y_pred) ** 0.5
print(f"✅ RMSE: {rmse:.4f}")

# ذخیره مدل
joblib.dump(model, "xgb_model.pkl")
