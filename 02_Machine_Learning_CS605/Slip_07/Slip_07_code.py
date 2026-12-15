# %% [markdown]
# # ML Slip 7 (CS-605-MJP)
# - **Q.1:** Fit Simple Linear Regression model to `Salary_positions.csv` data. Predict salaries of Level 11 and Level 12 employees.
# - **Q.2:** Implement Naive Bayes on weather forecast dataset.

# %%
# Q.1: Simple Linear Regression on Salary_positions.csv
import os
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

if os.path.exists("Salary_positions.csv"):
    df = pd.read_csv("Salary_positions.csv")
else:
    df = pd.DataFrame({
        "Position": ["Business Analyst", "Junior Consultant", "Senior Consultant", "Manager",
                     "Country Manager", "Region Manager", "Partner", "Senior Partner", "C-level", "CEO"],
        "Level":    [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        "Salary":   [45000, 50000, 60000, 80000, 110000, 150000, 200000, 300000, 500000, 1000000]
    })

X = df[["Level"]].values
y = df["Salary"].values

model = LinearRegression()
model.fit(X, y)

print("Predicted Salary for Level 11:", model.predict([[11]])[0])
print("Predicted Salary for Level 12:", model.predict([[12]])[0])

plt.scatter(X, y, color="red", label="Actual")
plt.plot(X, model.predict(X), color="blue", label="Simple Linear Regression")
plt.xlabel("Position Level")
plt.ylabel("Salary")
plt.title("Simple Linear Regression - Salary Positions")
plt.legend()
plt.show()

# %%
# Q.2: Naive Bayes on Weather Forecast Dataset
from sklearn.preprocessing import LabelEncoder
from sklearn.naive_bayes import CategoricalNB, GaussianNB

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

Xw = df_enc[["Outlook", "Temperature", "Humidity", "Windy"]]
yw = df_enc["Play"]

nb = GaussianNB()
nb.fit(Xw, yw)
print("Training Accuracy:", nb.score(Xw, yw))

# Predict for: Sunny, Cool, High, True
test_sample = pd.DataFrame([{
    "Outlook": encoders["Outlook"].transform(["Sunny"])[0],
    "Temperature": encoders["Temperature"].transform(["Cool"])[0],
    "Humidity": encoders["Humidity"].transform(["High"])[0],
    "Windy": encoders["Windy"].transform(["True"])[0],
}])
pred = nb.predict(test_sample)
print("Prediction for (Sunny, Cool, High, Windy=True) -> Play:", encoders["Play"].inverse_transform(pred)[0])
