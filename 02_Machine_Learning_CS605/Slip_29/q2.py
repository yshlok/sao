import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score

df = pd.read_csv("employees.csv").dropna()
x = df[['Income']]
sc = StandardScaler()
xs = sc.fit_transform(x)

wcss, best_k, best_s = [], 2, -1
for k in range(2, 11):
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    lb = km.fit_predict(xs)
    wcss.append(km.inertia_)
    s = silhouette_score(xs, lb)
    print("k:", k, "sil:", s)
    if s > best_s:
        best_s, best_k = s, k

print("best k:", best_k)
plt.plot(range(2, 11), wcss, marker='o')
plt.title("Elbow")
plt.show()

km = KMeans(n_clusters=best_k, random_state=42, n_init=10)
df['cluster'] = km.fit_predict(xs)
print(df[['Income', 'cluster']].head(10))
