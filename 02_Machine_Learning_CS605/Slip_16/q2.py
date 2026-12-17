import matplotlib.pyplot as plt
from sklearn.datasets import fetch_openml
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

b = fetch_openml(name='boston', version=1, as_frame=True)
x = b.data[['RM']].values
y = b.target.astype(float).values

xtr, xte, ytr, yte = train_test_split(x, y, test_size=0.2, random_state=42)
m = LinearRegression()
m.fit(xtr, ytr)
yp = m.predict(xte)

print("r2:", r2_score(yte, yp))
print("pred 6.5:", m.predict([[6.5]])[0])

plt.scatter(x, y)
plt.plot(x, m.predict(x), color='red')
plt.xlabel("RM")
plt.ylabel("Price")
plt.show()
