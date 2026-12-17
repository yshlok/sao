import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures

df = pd.read_csv("Salary_positions.csv")
x = df[['Level']].values
y = df['Salary']

poly = PolynomialFeatures(degree=4)
xp = poly.fit_transform(x)

m = LinearRegression()
m.fit(xp, y)
print("lvl 6.5:", m.predict(poly.transform([[6.5]]))[0])

plt.scatter(x, y)
plt.plot(x, m.predict(xp), color='red')
plt.xlabel("Level")
plt.ylabel("Salary")
plt.show()
