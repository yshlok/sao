import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import AgglomerativeClustering
from scipy.cluster.hierarchy import dendrogram, linkage

df = pd.read_csv("Wholesale customers data.csv")
x = df.iloc[:, 2:]

sc = StandardScaler()
xs = sc.fit_transform(x)

dendrogram(linkage(xs, method='ward'))
plt.title("Dendrogram")
plt.show()

ac = AgglomerativeClustering(n_clusters=3, linkage='ward')
df['cluster'] = ac.fit_predict(xs)
print(pd.crosstab(df['Region'], df['cluster']))
