import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

df = pd.read_csv("Salary_positions.csv")
x = df[['Level']].values
y = df['Salary']

m = LinearRegression()
m.fit(x, y)

print("lvl 11:", m.predict([[11]])[0])
print("lvl 12:", m.predict([[12]])[0])

plt.scatter(x, y)
plt.plot(x, m.predict(x), color='red')
plt.xlabel("Level")
plt.ylabel("Salary")
plt.show()
