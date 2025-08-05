import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, LSTM
import joblib

# Load data
df = pd.read_csv("data/processed_dataset.csv")
df = df.dropna().replace([np.inf, -np.inf], np.nan).dropna()
df = df.select_dtypes(include=["float64", "int64"])

target_column = "Return"
if target_column not in df.columns:
    raise ValueError(f"'{target_column}' column not found!")

X = df.drop(columns=[target_column]).values
y = df[target_column].values

# Normalize
scaler = MinMaxScaler()
X_scaled = scaler.fit_transform(X)

# Reshape for LSTM: (samples, timesteps, features)
X_reshaped = X_scaled.reshape((X_scaled.shape[0], 1, X_scaled.shape[1]))

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X_reshaped, y, test_size=0.2, random_state=42)

# Model
model = Sequential()
model.add(LSTM(units=50, input_shape=(X_train.shape[1], X_train.shape[2])))
model.add(Dense(1))
model.compile(optimizer='adam', loss='mean_squared_error')

# Train
model.fit(X_train, y_train, epochs=30, batch_size=64, validation_data=(X_test, y_test))

# Predict
y_pred = model.predict(X_test)

# RMSE
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
print(f"✅ RMSE: {rmse:.4f}")

# Save model
model.save("lstm_model.keras")
model.save("lstm_model.h5")
