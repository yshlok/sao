import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

df = pd.read_csv("diabetes.csv")
x = df.iloc[:, :-1]
y = df.iloc[:, -1]

xtr, xte, ytr, yte = train_test_split(x, y, test_size=0.2, random_state=42)
sc = StandardScaler()
xtr = sc.fit_transform(xtr)
xte = sc.transform(xte)

best_k, best_acc = 1, 0
for k in range(1, 21):
    m = KNeighborsClassifier(n_neighbors=k)
    m.fit(xtr, ytr)
    acc = accuracy_score(yte, m.predict(xte))
    if acc > best_acc:
        best_acc, best_k = acc, k

print("best k:", best_k, "acc:", best_acc)
kn = KNeighborsClassifier(n_neighbors=best_k)
kn.fit(xtr, ytr)
p = kn.predict(sc.transform([[6, 148, 72, 35, 0, 33.6, 0.627, 50]]))
print("pred:", p[0])
