import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

df = pd.read_csv("FuelConsumption.csv")
x = df[['ENGINESIZE', 'CYLINDERS', 'FUELCONSUMPTION_COMB']].values
y = df['CO2EMISSIONS']

xtr, xte, ytr, yte = train_test_split(x, y, test_size=0.2, random_state=42)
m = LinearRegression()
m.fit(xtr, ytr)
yp = m.predict(xte)

print("r2:", r2_score(yte, yp))
print("mse:", mean_squared_error(yte, yp))
print("pred:", m.predict([[2.0, 4, 8.5]])[0])
