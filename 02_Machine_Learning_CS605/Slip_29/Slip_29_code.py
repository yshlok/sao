# %% [markdown]
# # ML Slip 29 (CS-605-MJP)
# - **Q.1:** Reduce Iris 4D data to 2D using PCA, train model, and predict new flower with given measurements.
# - **Q.2:** K-Means clustering to classify employees into income groups (drop nulls, use Elbow method & Silhouette Score to find k).

# %%
# Q.1: PCA (4D -> 2D) on Iris, Train Model & Predict New Flower
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

iris = load_iris()
scaler = StandardScaler()
X_scaled = scaler.fit_transform(iris.data)

pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

X_train, X_test, y_train, y_test = train_test_split(X_pca, iris.target, test_size=0.2, random_state=42)
clf = LogisticRegression().fit(X_train, y_train)
print("Model Accuracy on 2D PCA Features:", accuracy_score(y_test, clf.predict(X_test)))

# Predict new flower: transform with same scaler & pca
new_flower = [[5.1, 3.5, 1.4, 0.2]]
new_flower_2d = pca.transform(scaler.transform(new_flower))
pred = clf.predict(new_flower_2d)[0]
print(f"Predicted Flower for {new_flower[0]}: {iris.target_names[pred]}")

# %%
# Q.2: K-Means on Employees Income Groups (Drop Nulls, Elbow & Silhouette Score)
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

df_emp = pd.DataFrame({
    "Age":    [24, 26, 28, np.nan, 35, 37, 39, 46, 48, 51, np.nan, 30],
    "Income": [28000, 31000, 33000, 40000, 62000, 65000, 68000, 95000, 99000, 105000, 50000, 35000]
})

print("Null values before dropna:\n", df_emp.isnull().sum())
df_emp = df_emp.dropna()
X_emp = df_emp[["Age", "Income"]].values

wcss = []
sil_scores = []
k_vals = range(2, 7)

for k in k_vals:
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = km.fit_predict(X_emp)
    wcss.append(km.inertia_)
    sil = silhouette_score(X_emp, labels)
    sil_scores.append(sil)
    print(f"K={k} | WCSS={km.inertia_:.1f} | Silhouette Score={sil:.4f}")

best_k = list(k_vals)[sil_scores.index(max(sil_scores))]
print(f"\nBest K by Silhouette Score: {best_k}")

fig, ax = plt.subplots(1, 2, figsize=(11, 4))
ax[0].plot(list(k_vals), wcss, marker="o")
ax[0].set_title("Elbow Method")
ax[0].set_xlabel("K")
ax[0].set_ylabel("WCSS")

ax[1].plot(list(k_vals), sil_scores, marker="s", color="green")
ax[1].set_title("Silhouette Score")
ax[1].set_xlabel("K")
ax[1].set_ylabel("Score")
plt.show()
