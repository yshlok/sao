# %% [markdown]
# # ML Slip 5 (CS-605-MJP)
# - **Q.1:** Multiple Linear Regression for Fuel Consumption dataset.
# - **Q.2:** K-Nearest Neighbors (KNN) ML algorithm on Iris dataset.

# %%
# Q.1: Multiple Linear Regression for Fuel Consumption Dataset
import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error

if os.path.exists("FuelConsumption.csv"):
    df_fuel = pd.read_csv("FuelConsumption.csv").dropna()
    X = df_fuel[["ENGINESIZE", "CYLINDERS", "FUELCONSUMPTION_COMB"]]
    y = df_fuel["CO2EMISSIONS"]
else:
    df_fuel = pd.DataFrame({
        "ENGINESIZE": [2.0, 2.4, 1.5, 3.5, 3.5, 3.5, 2.0, 3.0, 2.5, 4.0],
        "CYLINDERS":  [4,   4,   4,   6,   6,   6,   4,   6,   4,   8],
        "FUELCONSUMPTION_COMB": [8.5, 9.6, 5.9, 11.1, 10.6, 10.0, 8.8, 10.8, 9.2, 13.5],
        "CO2EMISSIONS": [196, 221, 136, 255, 244, 230, 202, 248, 212, 310]
    })
    X = df_fuel[["ENGINESIZE", "CYLINDERS", "FUELCONSUMPTION_COMB"]]
    y = df_fuel["CO2EMISSIONS"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LinearRegression().fit(X_train, y_train)
y_pred = model.predict(X_test)

print("Coefficients:", model.coef_)
print("R2 Score    :", r2_score(y_test, y_pred))
print("MSE         :", mean_squared_error(y_test, y_pred))

# %%
# Q.2: K-Nearest Neighbors (KNN) on Iris Dataset
from sklearn.datasets import load_iris
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(iris.data, iris.target, test_size=0.2, random_state=42)

knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train, y_train)
y_pred = knn.predict(X_test)

print("KNN Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred, target_names=iris.target_names))

# Predict a new sample
new_flower = [[5.1, 3.5, 1.4, 0.2]]
print("Predicted Species for [5.1, 3.5, 1.4, 0.2]:", iris.target_names[knn.predict(new_flower)[0]])
