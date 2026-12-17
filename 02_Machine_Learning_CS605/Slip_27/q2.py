import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.metrics import r2_score

df = pd.read_csv("Salary_positions.csv")
x = df[['Level']].values
y = df['Salary'].values

lr = LinearRegression()
lr.fit(x, y)
r2_l = r2_score(y, lr.predict(x))

poly = PolynomialFeatures(degree=4)
xp = poly.fit_transform(x)
pr = LinearRegression()
pr.fit(xp, y)
r2_p = r2_score(y, pr.predict(xp))

print("linear r2:", r2_l)
print("poly r2:", r2_p)
print("poly lvl 11:", pr.predict(poly.transform([[11]]))[0])
print("poly lvl 12:", pr.predict(poly.transform([[12]]))[0])

plt.scatter(x, y)
plt.plot(x, lr.predict(x), color='blue')
plt.plot(x, pr.predict(xp), color='red')
plt.xlabel("Level")
plt.ylabel("Salary")
plt.show()
