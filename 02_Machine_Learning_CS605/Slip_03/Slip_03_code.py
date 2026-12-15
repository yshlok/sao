# %% [markdown]
# # ML Slip 3 (CS-605-MJP)
# - **Q.1:** Multiple Linear Regression for house price dataset (train/test split).
# - **Q.2:** Logistic Regression on `crash.csv` (age, speed -> survived 1/0).

# %%
# Q.1: Multiple Linear Regression for House Price Dataset
import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error

if os.path.exists("house_price.csv"):
    df = pd.read_csv("house_price.csv").dropna()
else:
    df = pd.DataFrame({
        "Area":     [1000, 1200, 1500, 1800, 2000, 2200, 2500, 2800, 3000, 3200],
        "Bedrooms": [2, 2, 3, 3, 3, 4, 4, 4, 5, 5],
        "Age":      [10, 8, 5, 12, 3, 7, 2, 15, 1, 4],
        "Price":    [45, 55, 70, 78, 95, 105, 125, 118, 150, 158]
    })

X = df.iloc[:, :-1]
y = df.iloc[:, -1]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
print("Coefficients:", model.coef_)
print("Intercept   :", model.intercept_)
print("R2 Score    :", r2_score(y_test, y_pred))
print("MSE         :", mean_squared_error(y_test, y_pred))

# %%
# Q.2: Logistic Regression on crash.csv (Age & Speed -> Survivability)
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix

if os.path.exists("crash.csv"):
    crash = pd.read_csv("crash.csv").dropna()
else:
    crash = pd.DataFrame({
        "Age":      [22, 45, 30, 60, 25, 50, 35, 70, 19, 40, 28, 55],
        "Speed":    [30, 75, 40, 80, 35, 70, 45, 90, 25, 65, 38, 85],
        "Survived": [1,  0,  1,  0,  1,  0,  1,  0,  1,  0,  1,  0]
    })

Xc = crash[["Age", "Speed"]]
yc = crash["Survived"]

Xc_train, Xc_test, yc_train, yc_test = train_test_split(Xc, yc, test_size=0.25, random_state=42)
clf = LogisticRegression()
clf.fit(Xc_train, yc_train)

yc_pred = clf.predict(Xc_test)
print("Accuracy:", accuracy_score(yc_test, yc_pred))
print("Confusion Matrix:\n", confusion_matrix(yc_test, yc_pred))

sample_pred = clf.predict([[30, 42]])
print("Predicted Survival for Age=30, Speed=42 mph:", "Survived (1)" if sample_pred[0] == 1 else "Not Survived (0)")
