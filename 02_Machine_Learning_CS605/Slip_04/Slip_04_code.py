# %% [markdown]
# # ML Slip 4 (CS-605-MJP)
# - **Q.1:** Implement K-Means algorithm on `mall_customers` dataset.
# - **Q.2:** Implement Simple Linear Regression for predicting house price.

# %%
# Q.1: K-Means Clustering on Mall Customers Dataset
import os
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

if os.path.exists("mall_customers.csv"):
    df_mall = pd.read_csv("mall_customers.csv")
elif os.path.exists("Mall_Customers.csv"):
    df_mall = pd.read_csv("Mall_Customers.csv")
else:
    df_mall = pd.DataFrame({
        "Annual Income (k$)":     [15, 16, 17, 45, 48, 50, 52, 75, 78, 80, 85, 88, 95, 100],
        "Spending Score (1-100)": [39, 81, 6,  55, 52, 48, 59, 82, 20, 88, 15, 90, 10, 85]
    })

X_mall = df_mall.iloc[:, -2:].values

# Elbow method
wcss = []
for k in range(1, 8):
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    km.fit(X_mall)
    wcss.append(km.inertia_)

plt.plot(range(1, 8), wcss, marker="o")
plt.title("Elbow Method")
plt.xlabel("Number of clusters (K)")
plt.ylabel("WCSS")
plt.show()

# Fit K-Means with K=5 (or min(5, len))
k_opt = min(5, len(X_mall))
kmeans = KMeans(n_clusters=k_opt, random_state=42, n_init=10)
labels = kmeans.fit_predict(X_mall)

plt.scatter(X_mall[:, 0], X_mall[:, 1], c=labels, cmap="rainbow", s=60)
plt.scatter(kmeans.cluster_centers_[:, 0], kmeans.cluster_centers_[:, 1], c="black", marker="X", s=200, label="Centroids")
plt.xlabel("Annual Income (k$)")
plt.ylabel("Spending Score (1-100)")
plt.title("Mall Customers K-Means Clusters")
plt.legend()
plt.show()

# %%
# Q.2: Simple Linear Regression for Predicting House Price
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score

df_house = pd.DataFrame({
    "Area_sqft": [800, 1000, 1200, 1500, 1800, 2000, 2300, 2600],
    "Price":     [40,  52,   60,   76,   92,   102,  118,  135]
})

X = df_house[["Area_sqft"]]
y = df_house["Price"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
lr = LinearRegression().fit(X_train, y_train)

print("R2 Score:", r2_score(y_test, lr.predict(X_test)))
print("Predicted Price for 1700 sqft:", lr.predict([[1700]])[0])

plt.scatter(X, y, color="blue")
plt.plot(X, lr.predict(X), color="red")
plt.xlabel("Area (sqft)")
plt.ylabel("Price")
plt.title("Simple Linear Regression - House Price")
plt.show()
