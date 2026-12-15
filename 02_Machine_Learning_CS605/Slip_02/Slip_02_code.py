# %% [markdown]
# # ML Slip 2 (CS-605-MJP)
# - **Q.1:** Simple Linear Regression for predicting house price (find all null values and remove them first).
# - **Q.2:** Agglomerative Clustering on Wholesale customer dataset to find annual spending clients in same region.

# %%
# Q.1: Simple Linear Regression for House Price (Find & Remove Nulls First)
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_squared_error

if os.path.exists("house_price.csv"):
    df = pd.read_csv("house_price.csv")
else:
    df = pd.DataFrame({
        "Area_sqft": [800, 1000, np.nan, 1200, 1500, 1800, 2000, 2200, np.nan, 2500],
        "Price":     [40,  50,   55,     62,   75,   90,   100,  112,  120,    130]
    })

print("Null values per column BEFORE cleaning:\n", df.isnull().sum())
df = df.dropna()
print("\nNull values per column AFTER dropna():\n", df.isnull().sum())

X = df.iloc[:, [0]].values
y = df.iloc[:, -1].values

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
print("\nR2 Score:", r2_score(y_test, y_pred))
print("MSE     :", mean_squared_error(y_test, y_pred))
print("Predicted Price for 1600 sqft:", model.predict([[1600]])[0])

plt.scatter(X, y, color="blue", label="Actual")
plt.plot(X, model.predict(X), color="red", label="Regression Line")
plt.xlabel("Area (sqft)")
plt.ylabel("Price")
plt.title("Simple Linear Regression - House Price")
plt.legend()
plt.show()

# %%
# Q.2: Agglomerative Clustering on Wholesale Customer Dataset
import scipy.cluster.hierarchy as sch
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import AgglomerativeClustering

if os.path.exists("Wholesale customers data.csv"):
    df_ws = pd.read_csv("Wholesale customers data.csv")
else:
    df_ws = pd.DataFrame({
        "Region": [1, 1, 1, 2, 2, 2, 3, 3, 3, 3],
        "Fresh":  [12669, 7057, 6353, 13265, 22615, 9413, 12126, 7579, 5963, 6006],
        "Milk":   [9656, 9810, 8808, 1196, 5410, 8259, 3199, 4956, 3648, 11093],
        "Grocery":[7561, 9568, 7684, 4221, 7198, 5126, 6975, 9426, 6192, 18881],
        "Frozen": [214, 1762, 2405, 6404, 3915, 666, 480, 1669, 425, 1159],
    })

features = df_ws.drop(columns=["Region", "Channel"], errors="ignore")
scaled = StandardScaler().fit_transform(features)

plt.figure(figsize=(8, 4))
sch.dendrogram(sch.linkage(scaled, method="ward"))
plt.title("Dendrogram - Wholesale Customers")
plt.xlabel("Clients")
plt.ylabel("Euclidean Distance")
plt.show()

hc = AgglomerativeClustering(n_clusters=3, linkage="ward")
df_ws["Cluster"] = hc.fit_predict(scaled)
print("\nClients grouped by Region and Cluster:")
print(df_ws.groupby(["Region", "Cluster"]).size())
