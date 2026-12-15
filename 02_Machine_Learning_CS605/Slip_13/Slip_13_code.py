# %% [markdown]
# # ML Slip 13 (CS-605-MJP)
# - **Q.1:** Create RNN model and analyze Google stock price dataset; find increasing/decreasing trend for next day.
# - **Q.2:** Simple Linear Regression for predicting house price.

# %%
# Q.1: RNN Model for Google Stock Price Trend Prediction
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler

if os.path.exists("Google_Stock_Price_Train.csv"):
    df_stock = pd.read_csv("Google_Stock_Price_Train.csv")
    prices = df_stock["Open"].astype(str).str.replace(",", "").astype(float).values.reshape(-1, 1)
else:
    # Realistic upward-trending synthetic stock series (100 days)
    np.random.seed(42)
    prices = (100 + np.cumsum(np.random.randn(100) * 1.2 + 0.3)).reshape(-1, 1)

scaler = MinMaxScaler()
scaled = scaler.fit_transform(prices)

seq_len = 10
X_seq, y_seq = [], []
for i in range(seq_len, len(scaled)):
    X_seq.append(scaled[i - seq_len:i, 0])
    y_seq.append(scaled[i, 0])
X_seq, y_seq = np.array(X_seq), np.array(y_seq)

try:
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import SimpleRNN, Dense

    X_rnn = X_seq.reshape((X_seq.shape[0], X_seq.shape[1], 1))
    model = Sequential([
        SimpleRNN(32, activation="tanh", input_shape=(seq_len, 1)),
        Dense(1)
    ])
    model.compile(optimizer="adam", loss="mse")
    model.fit(X_rnn, y_seq, epochs=15, batch_size=8, verbose=0)

    last_seq = scaled[-seq_len:].reshape((1, seq_len, 1))
    next_scaled = model.predict(last_seq, verbose=0)
except Exception:
    # Lightweight fallback if TensorFlow isn't installed
    from sklearn.neural_network import MLPRegressor
    model = MLPRegressor(hidden_layer_sizes=(32,), max_iter=500, random_state=42)
    model.fit(X_seq, y_seq)
    next_scaled = model.predict(scaled[-seq_len:].reshape(1, -1)).reshape(1, 1)

next_price = scaler.inverse_transform(next_scaled)[0][0]
last_price = prices[-1][0]
trend = "INCREASING" if next_price > last_price else "DECREASING"

print(f"Last Day Price : {last_price:.2f}")
print(f"Next Day Pred  : {next_price:.2f}")
print(f"Predicted Trend: {trend}")

plt.plot(prices, label="Google Stock Price")
plt.title("Google Stock Price Series")
plt.xlabel("Days")
plt.ylabel("Price")
plt.legend()
plt.show()

# %%
# Q.2: Simple Linear Regression for House Price
from sklearn.linear_model import LinearRegression

df_house = pd.DataFrame({
    "Area_sqft": [800, 1000, 1200, 1500, 1800, 2100, 2400],
    "Price":     [40,  50,   62,   75,   90,   105,  120]
})
lr = LinearRegression().fit(df_house[["Area_sqft"]], df_house["Price"])
print("Predicted Price for 1650 sqft:", lr.predict([[1650]])[0])

plt.scatter(df_house["Area_sqft"], df_house["Price"], color="blue")
plt.plot(df_house["Area_sqft"], lr.predict(df_house[["Area_sqft"]]), color="red")
plt.xlabel("Area (sqft)")
plt.ylabel("Price")
plt.title("Simple Linear Regression - House Price")
plt.show()
