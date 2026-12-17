import pandas as pd
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

df = pd.read_csv("house_price.csv").dropna()
x = df[['Area']].values
y = df['Price']

poly = PolynomialFeatures(degree=3)
xp = poly.fit_transform(x)

m = LinearRegression()
m.fit(xp, y)
print("r2:", r2_score(y, m.predict(xp)))
print("pred 2000:", m.predict(poly.transform([[2000]]))[0])
