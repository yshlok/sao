from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

iris = load_iris()
xtr, xte, ytr, yte = train_test_split(iris.data, iris.target, test_size=0.2, random_state=42)

kn = KNeighborsClassifier(n_neighbors=5)
kn.fit(xtr, ytr)
yp = kn.predict(xte)

print("acc:", accuracy_score(yte, yp))
print(confusion_matrix(yte, yp))
p = kn.predict([[5.1, 3.5, 1.4, 0.2]])
print("pred:", iris.target_names[p[0]])
