import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

cols = ['variance', 'skewness', 'curtosis', 'entropy', 'class']
df = pd.read_csv("data_banknote_authentication.txt", header=None, names=cols)

x = df.iloc[:, :-1]
y = df.iloc[:, -1]
xtr, xte, ytr, yte = train_test_split(x, y, test_size=0.2, random_state=42)

dt = DecisionTreeClassifier(criterion='entropy', random_state=42)
dt.fit(xtr, ytr)
yp = dt.predict(xte)

print("acc:", accuracy_score(yte, yp))
print(confusion_matrix(yte, yp))
