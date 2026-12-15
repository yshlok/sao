# %% [markdown]
# # ML Slip 9 (CS-605-MJP)
# - **Q.1:** Implement Ridge & Lasso Regression on `boston_houses.csv` (`RM` & `Price`), train/test split, fit line with Ridge, predict for 5 rooms, compare results.
# - **Q.2:** Implement Linear SVM using `UniversalBank.csv`.

# %%
# Q.1: Ridge & Lasso Regression on boston_houses.csv (RM and Price)
import os
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import Ridge, Lasso
from sklearn.metrics import r2_score, mean_squared_error

if os.path.exists("boston_houses.csv"):
    df_b = pd.read_csv("boston_houses.csv").dropna()
else:
    df_b = pd.DataFrame({
        "RM":    [4.5, 4.9, 5.2, 5.5, 5.8, 6.1, 6.4, 6.7, 7.0, 7.3, 7.7, 8.1],
        "Price": [13.5, 16.0, 18.2, 20.5, 21.8, 24.0, 27.5, 31.0, 34.5, 39.0, 44.0, 48.5]
    })

X = df_b[["RM"]]
y = df_b["Price"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

ridge = Ridge(alpha=1.0).fit(X_train, y_train)
lasso = Lasso(alpha=0.1).fit(X_train, y_train)

ridge_pred = ridge.predict(X_test)
lasso_pred = lasso.predict(X_test)

print("--- Comparison ---")
print(f"Ridge -> R2: {r2_score(y_test, ridge_pred):.4f}, MSE: {mean_squared_error(y_test, ridge_pred):.4f}, Price(5 rooms): {ridge.predict([[5]])[0]:.2f}")
print(f"Lasso -> R2: {r2_score(y_test, lasso_pred):.4f}, MSE: {mean_squared_error(y_test, lasso_pred):.4f}, Price(5 rooms): {lasso.predict([[5]])[0]:.2f}")

plt.scatter(X, y, color="blue", label="Actual Data")
plt.plot(X, ridge.predict(X), color="red", label="Ridge Regression Line")
plt.xlabel("Number of Rooms (RM)")
plt.ylabel("House Price")
plt.title("Ridge Regression (RM vs Price)")
plt.legend()
plt.show()

# %%
# Q.2: Linear SVM using UniversalBank.csv
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report

if os.path.exists("UniversalBank.csv"):
    bank = pd.read_csv("UniversalBank.csv").dropna()
    bank = bank.drop(columns=["ID", "ZIP Code"], errors="ignore")
    Xb = bank.drop(columns=["Personal Loan"])
    yb = bank["Personal Loan"]
else:
    bank = pd.DataFrame({
        "Age": [25, 45, 35, 50, 23, 52, 40, 30, 48, 28, 55, 33],
        "Income": [49, 134, 11, 160, 45, 180, 95, 30, 145, 55, 190, 42],
        "CCAvg": [1.6, 4.5, 1.0, 5.2, 1.2, 6.0, 3.1, 0.8, 4.8, 1.5, 6.5, 1.1],
        "Education": [1, 3, 1, 3, 2, 3, 2, 1, 3, 1, 3, 2],
        "Personal Loan": [0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0]
    })
    Xb = bank.drop(columns=["Personal Loan"])
    yb = bank["Personal Loan"]

Xb_train, Xb_test, yb_train, yb_test = train_test_split(Xb, yb, test_size=0.25, random_state=42)
scaler = StandardScaler()
Xb_train_s = scaler.fit_transform(Xb_train)
Xb_test_s = scaler.transform(Xb_test)

svm_linear = SVC(kernel="linear", random_state=42)
svm_linear.fit(Xb_train_s, yb_train)
yb_pred = svm_linear.predict(Xb_test_s)

print("Linear SVM Accuracy:", accuracy_score(yb_test, yb_pred))
print("\nClassification Report:\n", classification_report(yb_test, yb_pred, zero_division=0))
