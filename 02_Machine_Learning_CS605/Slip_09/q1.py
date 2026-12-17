import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import Ridge, Lasso
from sklearn.metrics import r2_score, mean_squared_error

df = pd.read_csv("boston_houses.csv")
x = df[['RM']].values
y = df['Price']

xtr, xte, ytr, yte = train_test_split(x, y, test_size=0.2, random_state=42)

rd = Ridge(alpha=1.0)
rd.fit(xtr, ytr)
rp = rd.predict(xte)

ls = Lasso(alpha=1.0)
ls.fit(xtr, ytr)
lp = ls.predict(xte)

print("ridge r2:", r2_score(yte, rp), "mse:", mean_squared_error(yte, rp), "5rm:", rd.predict([[5]])[0])
print("lasso r2:", r2_score(yte, lp), "mse:", mean_squared_error(yte, lp), "5rm:", ls.predict([[5]])[0])

plt.scatter(x, y)
plt.plot(x, rd.predict(x), color='red')
plt.xlabel("RM")
plt.ylabel("Price")
plt.show()
