# %% [markdown]
# # ML Slip 10 (CS-605-MJP)
# - **Q.1:** Transform data with Principal Component Analysis (PCA) using Iris dataset.
# - **Q.2:** Scatter Plot for Iris Dataset + convert categorical values into numeric.

# %%
# Q.1: PCA on Iris Dataset (4D -> 2D)
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

iris = load_iris()
X_scaled = StandardScaler().fit_transform(iris.data)

pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

print("Original shape:", iris.data.shape)
print("Reduced shape :", X_pca.shape)
print("Explained variance ratio:", pca.explained_variance_ratio_)

plt.figure(figsize=(7, 5))
plt.scatter(X_pca[:, 0], X_pca[:, 1], c=iris.target, cmap="viridis", edgecolor="k")
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.title("Iris Dataset after PCA (4D -> 2D)")
plt.grid(True)
plt.show()

# %%
# Q.2: Scatter Plot for Iris Dataset + Convert Categorical to Numeric
from sklearn.preprocessing import LabelEncoder

df_iris = pd.DataFrame(iris.data, columns=iris.feature_names)
df_iris["species"] = [iris.target_names[i] for i in iris.target]

le = LabelEncoder()
df_iris["species_num"] = le.fit_transform(df_iris["species"])
print(df_iris[["species", "species_num"]].drop_duplicates())

plt.figure(figsize=(7, 5))
plt.scatter(df_iris["sepal length (cm)"], df_iris["petal length (cm)"], c=df_iris["species_num"], cmap="plasma", edgecolor="k")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Petal Length (cm)")
plt.title("Iris Scatter Plot (Categorical -> Numeric)")
plt.grid(True)
plt.show()
