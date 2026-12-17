from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

iris = load_iris()
sc = StandardScaler()
xs = sc.fit_transform(iris.data)

pca = PCA(n_components=2)
xp = pca.fit_transform(xs)

xtr, xte, ytr, yte = train_test_split(xp, iris.target, test_size=0.2, random_state=42)
m = SVC(kernel='rbf')
m.fit(xtr, ytr)
print("acc:", accuracy_score(yte, m.predict(xte)))

nf = pca.transform(sc.transform([[5.1, 3.5, 1.4, 0.2]]))
print("pred:", iris.target_names[m.predict(nf)[0]])
