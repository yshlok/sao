# %% [markdown]
# # ML Slip 6 (CS-605-MJP)
# - **Q.1:** Polynomial Linear Regression for Boston Housing Dataset.
# - **Q.2:** K-Means clustering to classify employees into income groups (drop missing/null values).

# %%
# Q.1: Polynomial Linear Regression for Boston Housing Dataset
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

if os.path.exists("boston_houses.csv"):
    df_b = pd.read_csv("boston_houses.csv").dropna()
    X = df_b[["RM"]].values
    y = df_b["Price"].values if "Price" in df_b.columns else df_b.iloc[:, -1].values
else:
    # Realistic sample RM vs Price (avoids deprecated load_boston)
    df_b = pd.DataFrame({
        "RM":    [4.5, 5.0, 5.5, 6.0, 6.3, 6.8, 7.2, 7.6, 8.0, 8.4],
        "Price": [14.0, 16.5, 20.0, 22.5, 24.8, 30.2, 35.5, 42.0, 48.0, 50.0]
    })
    X = df_b[["RM"]].values
    y = df_b["Price"].values

poly = PolynomialFeatures(degree=3)
X_poly = poly.fit_transform(X)

model = LinearRegression().fit(X_poly, y)
y_pred = model.predict(X_poly)
print("Polynomial Regression R2 Score:", r2_score(y, y_pred))

X_sorted = np.sort(X, axis=0)
plt.scatter(X, y, color="blue", label="Actual")
plt.plot(X_sorted, model.predict(poly.transform(X_sorted)), color="red", label="Polynomial Fit")
plt.xlabel("Average Rooms (RM)")
plt.ylabel("House Price")
plt.title("Polynomial Linear Regression - Boston Housing")
plt.legend()
plt.show()

# %%
# Q.2: K-Means Clustering for Employees Income Groups (with Null Removal)
from sklearn.cluster import KMeans

df_emp = pd.DataFrame({
    "Age":    [25, 27, np.nan, 35, 38, 40, 45, 48, 52, np.nan, 29, 42],
    "Income": [30000, 32000, 35000, 60000, 65000, 68000, 95000, 98000, 105000, 50000, 34000, 72000]
})

print("Missing values before dropna:\n", df_emp.isnull().sum())
df_emp = df_emp.dropna()

kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df_emp["Income_Group"] = kmeans.fit_predict(df_emp[["Age", "Income"]])
print("\nClustered Employees:\n", df_emp)

plt.scatter(df_emp["Age"], df_emp["Income"], c=df_emp["Income_Group"], cmap="viridis", s=80)
plt.xlabel("Age")
plt.ylabel("Income")
plt.title("Employee Income Clusters (K-Means)")
plt.show()
