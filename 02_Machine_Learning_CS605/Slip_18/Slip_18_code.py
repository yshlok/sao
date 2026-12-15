# %% [markdown]
# # ML Slip 18 (CS-605-MJP)
# - **Q.1:** Implement K-Means algorithm on a Diabetes dataset.
# - **Q.2:** Implement Polynomial Linear Regression for `salary_positions` dataset.

# %%
# Q.1: K-Means Clustering on Diabetes Dataset
import os
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_diabetes
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

if os.path.exists("diabetes.csv"):
    df_d = pd.read_csv("diabetes.csv").dropna()
    X_d = df_d.iloc[:, :-1].values
else:
    X_d = load_diabetes().data

X_scaled = StandardScaler().fit_transform(X_d)
kmeans = KMeans(n_clusters=2, random_state=42, n_init=10)
clusters = kmeans.fit_predict(X_scaled)

print("Cluster counts:", pd.Series(clusters).value_counts().to_dict())
plt.scatter(X_scaled[:, 0], X_scaled[:, 2], c=clusters, cmap="coolwarm", edgecolor="k")
plt.xlabel("Feature 1 (scaled)")
plt.ylabel("Feature 3 (scaled)")
plt.title("K-Means Clustering on Diabetes Dataset (K=2)")
plt.show()

# %%
# Q.2: Polynomial Linear Regression on salary_positions dataset
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

if os.path.exists("Salary_positions.csv"):
    df_s = pd.read_csv("Salary_positions.csv")
else:
    df_s = pd.DataFrame({
        "Level":  [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        "Salary": [45000, 50000, 60000, 80000, 110000, 150000, 200000, 300000, 500000, 1000000]
    })

X = df_s[["Level"]].values
y = df_s["Salary"].values

poly = PolynomialFeatures(degree=4)
X_poly = poly.fit_transform(X)
poly_reg = LinearRegression().fit(X_poly, y)

print("Polynomial Regression R2 Score:", r2_score(y, poly_reg.predict(X_poly)))
plt.scatter(X, y, color="red", label="Actual")
plt.plot(X, poly_reg.predict(X_poly), color="blue", label="Polynomial Fit")
plt.xlabel("Level")
plt.ylabel("Salary")
plt.title("Polynomial Linear Regression - Salary Positions")
plt.legend()
plt.show()
