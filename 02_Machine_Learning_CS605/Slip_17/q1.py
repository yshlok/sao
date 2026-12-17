import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier, AdaBoostClassifier, VotingClassifier, StackingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

df = pd.read_csv("diabetes.csv")
x = df.iloc[:, :-1]
y = df.iloc[:, -1]

xtr, xte, ytr, yte = train_test_split(x, y, test_size=0.2, random_state=42)
sc = StandardScaler()
xtr = sc.fit_transform(xtr)
xte = sc.transform(xte)

rf = RandomForestClassifier(n_estimators=100, random_state=42)
ada = AdaBoostClassifier(n_estimators=100, random_state=42)
lr = LogisticRegression(max_iter=1000)
kn = KNeighborsClassifier()
vt = VotingClassifier(estimators=[('lr', lr), ('rf', rf), ('kn', kn)], voting='hard')
st = StackingClassifier(estimators=[('rf', rf), ('kn', kn), ('dt', DecisionTreeClassifier())], final_estimator=LogisticRegression())

for name, m in [("RF", rf), ("Boost", ada), ("Voting", vt), ("Stack", st)]:
    m.fit(xtr, ytr)
    print(name, accuracy_score(yte, m.predict(xte)))
