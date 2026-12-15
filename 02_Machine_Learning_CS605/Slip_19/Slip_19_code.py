# %% [markdown]
# # ML Slip 19 (CS-605-MJP)
# - **Q.1:** Fit Simple Linear & Polynomial Linear Regression models to `Salary_positions.csv`. Compare fit and predict Level 11 & 12 salaries.
# - **Q.2:** Implement Naive Bayes on weather forecast dataset.

# %%
# Q.1: Simple vs Polynomial Linear Regression on Salary_positions.csv
import os
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.metrics import r2_score

if os.path.exists("Salary_positions.csv"):
    df = pd.read_csv("Salary_positions.csv")
else:
    df = pd.DataFrame({
        "Level":  [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        "Salary": [45000, 50000, 60000, 80000, 110000, 150000, 200000, 300000, 500000, 1000000]
    })

X = df[["Level"]].values
y = df["Salary"].values

lin_reg = LinearRegression().fit(X, y)
poly = PolynomialFeatures(degree=4)
X_poly = poly.fit_transform(X)
poly_reg = LinearRegression().fit(X_poly, y)

print(f"Simple Linear R2     : {r2_score(y, lin_reg.predict(X)):.4f}")
print(f"Polynomial (deg 4) R2: {r2_score(y, poly_reg.predict(X_poly)):.4f}  --> More accurate!")
print("Predicted Salary Level 11:", round(poly_reg.predict(poly.transform([[11]]))[0], 2))
print("Predicted Salary Level 12:", round(poly_reg.predict(poly.transform([[12]]))[0], 2))

plt.scatter(X, y, color="red", label="Actual")
plt.plot(X, lin_reg.predict(X), color="blue", label="Simple Linear")
plt.plot(X, poly_reg.predict(X_poly), color="green", label="Polynomial")
plt.legend()
plt.show()

# %%
# Q.2: Naive Bayes on Weather Forecast Dataset
from sklearn.preprocessing import LabelEncoder
from sklearn.naive_bayes import GaussianNB

weather = pd.DataFrame({
    "Outlook":     ["Sunny", "Sunny", "Overcast", "Rainy", "Rainy", "Rainy", "Overcast", "Sunny", "Sunny", "Rainy", "Sunny", "Overcast", "Overcast", "Rainy"],
    "Temperature": ["Hot",   "Hot",   "Hot",      "Mild",  "Cool",  "Cool",  "Cool",     "Mild",  "Cool",  "Mild",  "Mild",  "Mild",     "Hot",      "Mild"],
    "Humidity":    ["High",  "High",  "High",     "High",  "Normal","Normal","Normal",   "High",  "Normal","Normal","Normal","High",     "Normal",   "High"],
    "Windy":       ["False", "True",  "False",    "False", "False", "True",  "True",     "False", "False", "False", "True",  "True",     "False",    "True"],
    "Play":        ["No",    "No",    "Yes",      "Yes",   "Yes",   "No",    "Yes",      "No",    "Yes",   "Yes",   "Yes",   "Yes",      "Yes",      "No"]
})

encoders = {}
df_enc = weather.copy()
for col in df_enc.columns:
    le = LabelEncoder()
    df_enc[col] = le.fit_transform(df_enc[col])
    encoders[col] = le

nb = GaussianNB().fit(df_enc[["Outlook", "Temperature", "Humidity", "Windy"]], df_enc["Play"])
print("Weather Naive Bayes Accuracy:", nb.score(df_enc[["Outlook", "Temperature", "Humidity", "Windy"]], df_enc["Play"]))
