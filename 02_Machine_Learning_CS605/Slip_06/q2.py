import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

df = pd.read_csv("employees.csv").dropna()
x = df[['Income']]

sc = StandardScaler()
xs = sc.fit_transform(x)

wcss = []
for i in range(1, 11):
    km = KMeans(n_clusters=i, random_state=42, n_init=10)
    km.fit(xs)
    wcss.append(km.inertia_)

plt.plot(range(1, 11), wcss, marker='o')
plt.title("Elbow")
plt.show()

km = KMeans(n_clusters=3, random_state=42, n_init=10)
df['cluster'] = km.fit_predict(xs)
print(df[['Income', 'cluster']].head(10))

plt.scatter(df.index, df['Income'], c=df['cluster'])
plt.xlabel("Employee")
plt.ylabel("Income")
plt.show()
