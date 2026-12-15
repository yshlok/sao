# %% [markdown]
# # ML Slip 23 (CS-605-MJP)
# - **Q.1:** Fit Simple Linear & Polynomial Linear Regression to `Salary_positions.csv`, compare accuracy, predict Level 11 & 12.
# - **Q.2:** Find all null values from a dataset and remove them.

# %%
# Q.1: Simple vs Polynomial Linear Regression on Salary_positions.csv
import os
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.metrics import r2_score

if os.path.exists("Salary_positions.csv"):
    df = pd.read_csv("Salary_positions.csv")
else:
    df = pd.DataFrame({
        "Level":  [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        "Salary": [45000, 50000, 60000, 80000, 110000, 150000, 200000, 300000, 500000, 1000000]
    })

X = df[["Level"]].values
y = df["Salary"].values

lin_reg = LinearRegression().fit(X, y)
poly = PolynomialFeatures(degree=4)
X_poly = poly.fit_transform(X)
poly_reg = LinearRegression().fit(X_poly, y)

print(f"Simple Linear R2     : {r2_score(y, lin_reg.predict(X)):.4f}")
print(f"Polynomial (deg 4) R2: {r2_score(y, poly_reg.predict(X_poly)):.4f}")
print("Predicted Level 11 Salary:", round(poly_reg.predict(poly.transform([[11]]))[0], 2))
print("Predicted Level 12 Salary:", round(poly_reg.predict(poly.transform([[12]]))[0], 2))

plt.scatter(X, y, color="red", label="Actual")
plt.plot(X, lin_reg.predict(X), color="blue", label="Simple")
plt.plot(X, poly_reg.predict(X_poly), color="green", label="Polynomial")
plt.legend()
plt.show()

# %%
# Q.2: Find All Null Values from a Dataset and Remove Them
import numpy as np

df_nulls = pd.DataFrame({
    "ID":    [1, 2, 3, 4, 5],
    "Name":  ["Asha", "Bala", None, "Deepa", "Esha"],
    "Score": [88, np.nan, 75, 92, np.nan]
})

print("Dataset with Nulls:\n", df_nulls)
print("\nNull counts:\n", df_nulls.isnull().sum())

df_cleaned = df_nulls.dropna()
print("\nAfter removing nulls:\n", df_cleaned)
