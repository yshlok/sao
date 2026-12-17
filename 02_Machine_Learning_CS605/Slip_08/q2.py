import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier, plot_tree

data = {
    'Outlook': ['Sunny','Sunny','Overcast','Rain','Rain','Rain','Overcast','Sunny','Sunny','Rain','Sunny','Overcast','Overcast','Rain'],
    'Temp': ['Hot','Hot','Hot','Mild','Cool','Cool','Cool','Mild','Cool','Mild','Mild','Mild','Hot','Mild'],
    'Humidity': ['High','High','High','High','Normal','Normal','Normal','High','Normal','Normal','Normal','High','Normal','High'],
    'Wind': ['Weak','Strong','Weak','Weak','Weak','Strong','Strong','Weak','Weak','Weak','Strong','Strong','Weak','Strong'],
    'Play': ['No','No','Yes','Yes','Yes','No','Yes','No','Yes','Yes','Yes','Yes','Yes','No']
}
df = pd.DataFrame(data)
le = LabelEncoder()
for c in df.columns:
    df[c] = le.fit_transform(df[c])

x = df.drop('Play', axis=1).values
y = df['Play']

dt = DecisionTreeClassifier(criterion='entropy', random_state=0)
dt.fit(x, y)
print("pred:", dt.predict([[2, 1, 1, 1]])[0])

plot_tree(dt, feature_names=['Outlook','Temp','Humidity','Wind'], class_names=['No','Yes'], filled=True)
plt.show()
