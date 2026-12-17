import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.preprocessing import LabelEncoder

iris = load_iris()
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df['species'] = iris.target_names[iris.target]
print(df.head())

le = LabelEncoder()
df['sp_num'] = le.fit_transform(df['species'])
print(df[['species', 'sp_num']].head())

plt.scatter(df['sepal length (cm)'], df['petal length (cm)'], c=df['sp_num'])
plt.xlabel("sepal length")
plt.ylabel("petal length")
plt.title("Iris Scatter Plot")
plt.show()
