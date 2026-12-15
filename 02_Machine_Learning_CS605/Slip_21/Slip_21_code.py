# %% [markdown]
# # ML Slip 21 (CS-605-MJP)
# - **Q.1:** Multiple Linear Regression for house price dataset (train/test split & predict).
# - **Q.2:** Linear SVM using `UniversalBank.csv`.

# %%
# Q.1: Multiple Linear Regression for House Price Dataset
import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

if os.path.exists("house_price.csv"):
    df = pd.read_csv("house_price.csv").dropna()
else:
    df = pd.DataFrame({
        "Area":     [1000, 1200, 1500, 1800, 2000, 2200, 2500, 2800, 3000, 3200],
        "Bedrooms": [2, 2, 3, 3, 3, 4, 4, 4, 5, 5],
        "Age":      [10, 8, 5, 12, 3, 7, 2, 15, 1, 4],
        "Price":    [45, 55, 70, 78, 95, 105, 125, 118, 150, 158]
    })

X_train, X_test, y_train, y_test = train_test_split(df.iloc[:, :-1], df.iloc[:, -1], test_size=0.2, random_state=42)
lr = LinearRegression().fit(X_train, y_train)
print("Predictions:", lr.predict(X_test))
print("R2 Score   :", r2_score(y_test, lr.predict(X_test)))

# %%
# Q.2: Linear SVM using UniversalBank.csv
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

if os.path.exists("UniversalBank.csv"):
    bank = pd.read_csv("UniversalBank.csv").dropna().drop(columns=["ID", "ZIP Code"], errors="ignore")
else:
    bank = pd.DataFrame({
        "Age": [25, 45, 35, 50, 23, 52, 40, 30, 48, 28, 55, 33],
        "Income": [49, 134, 11, 160, 45, 180, 95, 30, 145, 55, 190, 42],
        "CCAvg": [1.6, 4.5, 1.0, 5.2, 1.2, 6.0, 3.1, 0.8, 4.8, 1.5, 6.5, 1.1],
        "Education": [1, 3, 1, 3, 2, 3, 2, 1, 3, 1, 3, 2],
        "Personal Loan": [0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0]
    })

Xb_train, Xb_test, yb_train, yb_test = train_test_split(bank.drop(columns=["Personal Loan"]), bank["Personal Loan"], test_size=0.25, random_state=42)
scaler = StandardScaler()
svm = SVC(kernel="linear").fit(scaler.fit_transform(Xb_train), yb_train)
print("Linear SVM Accuracy:", accuracy_score(yb_test, svm.predict(scaler.transform(Xb_test))))
