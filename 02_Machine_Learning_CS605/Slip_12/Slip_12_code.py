# %% [markdown]
# # ML Slip 12 (CS-605-MJP)
# - **Q.1:** K-Nearest Neighbors (KNN) ML algorithm on Iris dataset.
# - **Q.2:** Fit Simple Linear & Polynomial Linear Regression to `Salary_positions.csv`. Compare accuracy and predict Level 11 & 12 salaries.

# %%
# Q.1: KNN on Iris Dataset
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(iris.data, iris.target, test_size=0.2, random_state=42)

knn = KNeighborsClassifier(n_neighbors=5).fit(X_train, y_train)
print("KNN Accuracy on Iris:", accuracy_score(y_test, knn.predict(X_test)))
print("Predicted flower for [5.9, 3.0, 5.1, 1.8]:", iris.target_names[knn.predict([[5.9, 3.0, 5.1, 1.8]])[0]])

# %%
# Q.2: Simple vs Polynomial Linear Regression on Salary_positions.csv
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

# Simple Linear Regression
lin_reg = LinearRegression().fit(X, y)
r2_lin = r2_score(y, lin_reg.predict(X))

# Polynomial Linear Regression (degree 4)
poly = PolynomialFeatures(degree=4)
X_poly = poly.fit_transform(X)
poly_reg = LinearRegression().fit(X_poly, y)
r2_poly = r2_score(y, poly_reg.predict(X_poly))

print(f"Simple Linear R2     : {r2_lin:.4f}")
print(f"Polynomial (deg 4) R2: {r2_poly:.4f}  --> Better fit!")
print("Poly Predicted Salary Level 11:", round(poly_reg.predict(poly.transform([[11]]))[0], 2))
print("Poly Predicted Salary Level 12:", round(poly_reg.predict(poly.transform([[12]]))[0], 2))

plt.scatter(X, y, color="red", label="Actual")
plt.plot(X, lin_reg.predict(X), color="blue", label="Simple Linear")
plt.plot(X, poly_reg.predict(X_poly), color="green", label="Polynomial (deg 4)")
plt.xlabel("Level")
plt.ylabel("Salary")
plt.title("Simple vs Polynomial Regression")
plt.legend()
plt.show()
