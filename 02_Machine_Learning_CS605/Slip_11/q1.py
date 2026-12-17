import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_openml
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

b = fetch_openml(name='boston', version=1, as_frame=True)
x = b.data[['RM']].values
y = b.target.astype(float).values

poly = PolynomialFeatures(degree=2)
xp = poly.fit_transform(x)

xtr, xte, ytr, yte = train_test_split(xp, y, test_size=0.2, random_state=42)
m = LinearRegression()
m.fit(xtr, ytr)
yp = m.predict(xte)

print("r2:", r2_score(yte, yp))
print("pred 6.5:", m.predict(poly.transform([[6.5]]))[0])

xs = np.sort(x, axis=0)
plt.scatter(x, y)
plt.plot(xs, m.predict(poly.transform(xs)), color='red')
plt.xlabel("RM")
plt.ylabel("Price")
plt.show()
