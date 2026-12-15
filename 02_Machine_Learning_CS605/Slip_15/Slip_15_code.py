# %% [markdown]
# # ML Slip 15 (CS-605-MJP)
# - **Q.1:** Create ANN and train on house price dataset to classify whether price is above average (1) or below average (0).
# - **Q.2:** Multiple Linear Regression for house price dataset.

# %%
# Q.1: ANN Binary Classification (House Price Above vs Below Average)
import os
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score

if os.path.exists("house_price.csv"):
    df = pd.read_csv("house_price.csv").dropna()
else:
    df = pd.DataFrame({
        "Area":     [800, 950, 1100, 1250, 1400, 1600, 1800, 2000, 2200, 2500, 2700, 3000],
        "Bedrooms": [2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 5, 5],
        "Age":      [15, 12, 10, 8, 9, 6, 5, 4, 3, 2, 2, 1],
        "Price":    [35, 42, 48, 55, 62, 75, 88, 100, 115, 130, 145, 160]
    })

avg_price = df.iloc[:, -1].mean()
df["Above_Avg"] = (df.iloc[:, -1] > avg_price).astype(int)
print(f"Average House Price: {avg_price:.2f}")

X = df.iloc[:, :-2].values
y = df["Above_Avg"].values

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

try:
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import Dense

    ann = Sequential([
        Dense(16, activation="relu", input_shape=(X_train_s.shape[1],)),
        Dense(8, activation="relu"),
        Dense(1, activation="sigmoid")
    ])
    ann.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
    ann.fit(X_train_s, y_train, epochs=30, batch_size=4, verbose=0)
    y_pred = (ann.predict(X_test_s, verbose=0) > 0.5).astype(int).flatten()
except Exception:
    from sklearn.neural_network import MLPClassifier
    ann = MLPClassifier(hidden_layer_sizes=(16, 8), activation="relu", max_iter=500, random_state=42)
    ann.fit(X_train_s, y_train)
    y_pred = ann.predict(X_test_s)

print("ANN Classification Accuracy:", accuracy_score(y_test, y_pred))

# %%
# Q.2: Multiple Linear Regression for House Price Dataset
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

Xr = df.iloc[:, :-2]
yr = df.iloc[:, -2]
Xr_train, Xr_test, yr_train, yr_test = train_test_split(Xr, yr, test_size=0.25, random_state=42)

mlr = LinearRegression().fit(Xr_train, yr_train)
print("Multiple Linear Regression R2 Score:", r2_score(yr_test, mlr.predict(Xr_test)))
print("Predicted Price for [2000, 3, 5]:", mlr.predict([[2000, 3, 5]])[0])
