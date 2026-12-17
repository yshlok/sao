import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

iris = load_iris()
sc = StandardScaler()
xs = sc.fit_transform(iris.data)

pca = PCA(n_components=2)
xp = pca.fit_transform(xs)
print("var ratio:", pca.explained_variance_ratio_)

plt.scatter(xp[:, 0], xp[:, 1], c=iris.target)
plt.xlabel("PC1")
plt.ylabel("PC2")
plt.show()
