import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score

data = {
    'Outlook': ['Sunny','Sunny','Overcast','Rain','Rain','Rain','Overcast','Sunny','Sunny','Rain','Sunny','Overcast','Overcast','Rain'],
    'Temp': ['Hot','Hot','Hot','Mild','Cool','Cool','Cool','Mild','Cool','Mild','Mild','Mild','Hot','Mild'],
    'Humidity': ['High','High','High','High','Normal','Normal','Normal','High','Normal','Normal','Normal','High','Normal','High'],
    'Windy': ['False','True','False','False','False','True','True','False','False','False','True','True','False','True'],
    'Play': ['No','No','Yes','Yes','Yes','No','Yes','No','Yes','Yes','Yes','Yes','Yes','No']
}
df = pd.DataFrame(data)
le = LabelEncoder()
for c in df.columns:
    df[c] = le.fit_transform(df[c])

x = df.drop('Play', axis=1).values
y = df['Play']
xtr, xte, ytr, yte = train_test_split(x, y, test_size=0.2, random_state=42)

nb = GaussianNB()
nb.fit(xtr, ytr)
yp = nb.predict(xte)
print("acc:", accuracy_score(yte, yp))
print("pred:", nb.predict([[2, 1, 0, 0]])[0])
