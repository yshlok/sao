from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

iris = load_iris()
xtr, xte, ytr, yte = train_test_split(iris.data, iris.target, test_size=0.2, random_state=42)

sc = StandardScaler()
xtr = sc.fit_transform(xtr)
xte = sc.transform(xte)

for k in ['linear', 'poly', 'rbf', 'sigmoid']:
    m = SVC(kernel=k)
    m.fit(xtr, ytr)
    print(k, accuracy_score(yte, m.predict(xte)))

bm = SVC(kernel='rbf')
bm.fit(xtr, ytr)
p = bm.predict(sc.transform([[5.1, 3.5, 1.4, 0.2]]))
print("pred:", iris.target_names[p[0]])
