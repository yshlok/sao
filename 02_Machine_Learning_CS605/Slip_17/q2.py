import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

data = {
    'Area': [1000, 1200, 1500, 1800, 2000, 2200, 2500, 2800, 3000, 3500],
    'Bedrooms': [2, 2, 3, 3, 3, 4, 4, 4, 5, 5],
    'Bathrooms': [1, 1, 2, 2, 2, 3, 3, 3, 4, 4],
    'Price': [200000, 240000, 300000, 360000, 400000, 440000, 500000, 560000, 600000, 700000]
}
df = pd.DataFrame(data)
x = df[['Area', 'Bedrooms', 'Bathrooms']].values
y = df['Price']

xtr, xte, ytr, yte = train_test_split(x, y, test_size=0.2, random_state=42)
m = LinearRegression()
m.fit(xtr, ytr)
yp = m.predict(xte)

print("r2:", r2_score(yte, yp))
print("mse:", mean_squared_error(yte, yp))
print("pred:", m.predict([[2600, 4, 3]])[0])
