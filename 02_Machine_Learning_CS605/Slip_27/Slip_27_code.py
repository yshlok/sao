# %% [markdown]
# # ML Slip 27 (CS-605-MJP)
# - **Q.1:** Multiple Linear Regression for house price dataset (train/test split & predict).
# - **Q.2:** Fit Simple Linear & Polynomial Linear Regression to `Salary_positions.csv`, compare fit, predict Level 11 & 12.

# %%
# Q.1: Multiple Linear Regression for House Price Dataset
import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

df_h = pd.DataFrame({
    "Area":     [1000, 1200, 1500, 1800, 2000, 2200, 2500, 2800, 3000, 3200],
    "Bedrooms": [2, 2, 3, 3, 3, 4, 4, 4, 5, 5],
    "Age":      [10, 8, 5, 12, 3, 7, 2, 15, 1, 4],
    "Price":    [45, 55, 70, 78, 95, 105, 125, 118, 150, 158]
})
X_train, X_test, y_train, y_test = train_test_split(df_h[["Area", "Bedrooms", "Age"]], df_h["Price"], test_size=0.2, random_state=42)
mlr = LinearRegression().fit(X_train, y_train)
print("Predictions:", mlr.predict(X_test))
print("R2 Score   :", r2_score(y_test, mlr.predict(X_test)))

# %%
# Q.2: Simple vs Polynomial Linear Regression on Salary_positions.csv
import matplotlib.pyplot as plt
from sklearn.preprocessing import PolynomialFeatures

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
