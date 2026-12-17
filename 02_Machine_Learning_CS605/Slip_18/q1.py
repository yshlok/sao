import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

df = pd.read_csv("diabetes.csv")
x = df.iloc[:, :-1]

sc = StandardScaler()
xs = sc.fit_transform(x)

km = KMeans(n_clusters=2, random_state=42, n_init=10)
df['cluster'] = km.fit_predict(xs)
print(df['cluster'].value_counts())

plt.scatter(df.iloc[:, 1], df.iloc[:, 5], c=df['cluster'])
plt.xlabel("Glucose")
plt.ylabel("BMI")
plt.show()
