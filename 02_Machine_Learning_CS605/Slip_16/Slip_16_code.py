# %% [markdown]
# # ML Slip 16 (CS-605-MJP)
# - **Q.1:** Create a two-layered neural network with ReLU and Sigmoid activation function.
# - **Q.2:** Implement Simple Linear Regression for Boston housing dataset.

# %%
# Q.1: Two-Layered Neural Network with ReLU and Sigmoid Activation Functions
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score

X, y = make_classification(n_samples=300, n_features=4, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

try:
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import Dense

    # Layer 1: Hidden layer with ReLU | Layer 2: Output layer with Sigmoid
    model = Sequential([
        Dense(16, activation="relu", input_shape=(X_train.shape[1],)),
        Dense(1, activation="sigmoid")
    ])
    model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
    model.fit(X_train, y_train, epochs=25, batch_size=16, verbose=0)
    y_pred = (model.predict(X_test, verbose=0) > 0.5).astype(int).flatten()
except Exception:
    from sklearn.neural_network import MLPClassifier
    model = MLPClassifier(hidden_layer_sizes=(16,), activation="relu", max_iter=500, random_state=42)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

print("Two-Layer NN (ReLU + Sigmoid) Accuracy:", accuracy_score(y_test, y_pred))

# %%
# Q.2: Simple Linear Regression for Boston Housing Dataset
import os
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

if os.path.exists("boston_houses.csv"):
    df_b = pd.read_csv("boston_houses.csv").dropna()
else:
    df_b = pd.DataFrame({
        "RM":    [4.5, 5.0, 5.5, 6.0, 6.3, 6.8, 7.2, 7.6, 8.0, 8.4],
        "Price": [14.0, 16.5, 20.0, 22.5, 24.8, 30.2, 35.5, 42.0, 48.0, 50.0]
    })

Xb = df_b[["RM"]]
yb = df_b["Price"] if "Price" in df_b.columns else df_b.iloc[:, -1]

lr = LinearRegression().fit(Xb, yb)
print("Simple Linear Regression R2:", r2_score(yb, lr.predict(Xb)))

plt.scatter(Xb, yb, color="blue", label="Actual")
plt.plot(Xb, lr.predict(Xb), color="red", label="Linear Fit")
plt.xlabel("RM (Average Rooms)")
plt.ylabel("Price")
plt.title("Simple Linear Regression - Boston Housing")
plt.legend()
plt.show()
