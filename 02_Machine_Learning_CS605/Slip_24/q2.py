import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, confusion_matrix

df = pd.read_csv("UniversalBank.csv").dropna()
x = df.drop(['ID', 'ZIP Code', 'Personal Loan'], axis=1, errors='ignore')
y = df['Personal Loan']

xtr, xte, ytr, yte = train_test_split(x, y, test_size=0.2, random_state=42)
sc = StandardScaler()
xtr = sc.fit_transform(xtr)
xte = sc.transform(xte)

sv = SVC(kernel='linear')
sv.fit(xtr, ytr)
yp = sv.predict(xte)

print("acc:", accuracy_score(yte, yp))
print(confusion_matrix(yte, yp))
