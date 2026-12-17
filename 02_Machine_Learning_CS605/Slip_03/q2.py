import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix

df = pd.read_csv("crash.csv").dropna()
x = df[['Age', 'Speed']].values
y = df['Survived']

xtr, xte, ytr, yte = train_test_split(x, y, test_size=0.2, random_state=42)
m = LogisticRegression()
m.fit(xtr, ytr)
yp = m.predict(xte)

print("acc:", accuracy_score(yte, yp))
print(confusion_matrix(yte, yp))
print("pred (30,40):", m.predict([[30, 40]])[0])
