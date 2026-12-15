# %% [markdown]
# # ML Slip 25 (CS-605-MJP)
# - **Q.1:** Polynomial Regression for house price dataset.
# - **Q.2:** Two-layered neural network with ReLU and Sigmoid activation function.

# %%
# Q.1: Polynomial Regression for House Price Dataset
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

df = pd.DataFrame({
    "Area_sqft": [700, 900, 1100, 1400, 1700, 2000, 2300, 2600, 3000],
    "Price":     [30,  38,  48,   68,   95,   130,  175,  230,  310]
})

X = df[["Area_sqft"]].values
y = df["Price"].values

poly = PolynomialFeatures(degree=2)
X_poly = poly.fit_transform(X)
model = LinearRegression().fit(X_poly, y)

print("Polynomial Regression R2:", r2_score(y, model.predict(X_poly)))
plt.scatter(X, y, color="blue", label="Actual")
plt.plot(X, model.predict(X_poly), color="red", label="Polynomial Fit")
plt.xlabel("Area (sqft)")
plt.ylabel("Price")
plt.title("Polynomial Regression - House Price")
plt.legend()
plt.show()

# %%
# Q.2: Two-Layered Neural Network with ReLU and Sigmoid Activation Functions
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score

X_nn, y_nn = make_classification(n_samples=300, n_features=4, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(X_nn, y_nn, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

try:
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import Dense
    nn = Sequential([
        Dense(16, activation="relu", input_shape=(X_train.shape[1],)),
        Dense(1, activation="sigmoid")
    ])
    nn.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
    nn.fit(X_train, y_train, epochs=25, batch_size=16, verbose=0)
    y_pred = (nn.predict(X_test, verbose=0) > 0.5).astype(int).flatten()
except Exception:
    from sklearn.neural_network import MLPClassifier
    nn = MLPClassifier(hidden_layer_sizes=(16,), activation="relu", max_iter=500, random_state=42)
    nn.fit(X_train, y_train)
    y_pred = nn.predict(X_test)

print("Two-Layer NN (ReLU + Sigmoid) Accuracy:", accuracy_score(y_test, y_pred))
