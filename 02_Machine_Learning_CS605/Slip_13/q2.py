import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

df = pd.read_csv("house_price.csv")
print(df.isnull().sum())
df = df.dropna()

x = df[['Area']].values
y = df['Price']
xtr, xte, ytr, yte = train_test_split(x, y, test_size=0.2, random_state=42)

m = LinearRegression()
m.fit(xtr, ytr)
yp = m.predict(xte)

print("mse:", mean_squared_error(yte, yp))
print("r2:", r2_score(yte, yp))
print("pred 1500:", m.predict([[1500]])[0])

plt.scatter(x, y)
plt.plot(x, m.predict(x), color='red')
plt.xlabel("Area")
plt.ylabel("Price")
plt.show()
