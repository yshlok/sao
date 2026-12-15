# %% [markdown]
# # ML Slip 11 (CS-605-MJP)
# - **Q.1:** Polynomial Regression for Boston Housing Dataset.
# - **Q.2:** Decision Tree Classifier on Banknote Authentication UCI dataset.

# %%
# Q.1: Polynomial Regression for Boston Housing Dataset
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

if os.path.exists("boston_houses.csv"):
    df_b = pd.read_csv("boston_houses.csv").dropna()
    X = df_b[["RM"]].values
    y = df_b["Price"].values if "Price" in df_b.columns else df_b.iloc[:, -1].values
else:
    df_b = pd.DataFrame({
        "RM":    [4.5, 5.0, 5.5, 6.0, 6.3, 6.8, 7.2, 7.6, 8.0, 8.4],
        "Price": [14.0, 16.5, 20.0, 22.5, 24.8, 30.2, 35.5, 42.0, 48.0, 50.0]
    })
    X = df_b[["RM"]].values
    y = df_b["Price"].values

poly = PolynomialFeatures(degree=3)
X_poly = poly.fit_transform(X)
model = LinearRegression().fit(X_poly, y)
print("Polynomial Regression R2 Score:", r2_score(y, model.predict(X_poly)))

X_sorted = np.sort(X, axis=0)
plt.scatter(X, y, color="blue", label="Actual")
plt.plot(X_sorted, model.predict(poly.transform(X_sorted)), color="red", label="Polynomial Curve")
plt.xlabel("RM (Rooms)")
plt.ylabel("Price")
plt.title("Polynomial Regression - Boston Housing")
plt.legend()
plt.show()

# %%
# Q.2: Decision Tree Classifier on Banknote Authentication Dataset
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

cols = ["variance", "skewness", "curtosis", "entropy", "class"]
if os.path.exists("data_banknote_authentication.txt"):
    banknote = pd.read_csv("data_banknote_authentication.txt", names=cols)
elif os.path.exists("BankNote_Authentication.csv"):
    banknote = pd.read_csv("BankNote_Authentication.csv")
else:
    banknote = pd.DataFrame({
        "variance": [3.62, 4.54, 3.86, 3.45, 0.32, -2.5, -1.8, -3.1, -0.7, -2.1],
        "skewness": [8.66, 8.16, -2.63, 9.52, -4.45, 2.1, -3.2, 1.5, 0.9, -1.7],
        "curtosis": [-2.80, -2.45, 1.92, -4.01, 4.57, -1.1, 5.2, -0.4, 2.3, 3.8],
        "entropy":  [-0.44, -1.46, 0.10, -3.59, -0.98, -2.3, -1.8, -2.9, -0.5, -1.2],
        "class":    [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]
    })

Xb = banknote.iloc[:, :-1]
yb = banknote.iloc[:, -1]

Xb_train, Xb_test, yb_train, yb_test = train_test_split(Xb, yb, test_size=0.25, random_state=42)
dt = DecisionTreeClassifier(random_state=42).fit(Xb_train, yb_train)
yb_pred = dt.predict(Xb_test)

print("Decision Tree Accuracy (Banknote):", accuracy_score(yb_test, yb_pred))
print("Confusion Matrix:\n", confusion_matrix(yb_test, yb_pred))
