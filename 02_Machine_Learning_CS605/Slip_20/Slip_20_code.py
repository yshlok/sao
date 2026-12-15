# %% [markdown]
# # ML Slip 20 (CS-605-MJP)
# - **Q.1:** Ridge & Lasso Regression on `boston_houses.csv` (`RM` & `Price`), train/test split, fit line with Ridge, predict for 5 rooms, compare.
# - **Q.2:** Decision Tree whether or not to play Tennis.

# %%
# Q.1: Ridge & Lasso Regression on boston_houses.csv (RM and Price)
import os
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import Ridge, Lasso
from sklearn.metrics import r2_score, mean_squared_error

if os.path.exists("boston_houses.csv"):
    df_b = pd.read_csv("boston_houses.csv").dropna()
else:
    df_b = pd.DataFrame({
        "RM":    [4.5, 4.9, 5.2, 5.5, 5.8, 6.1, 6.4, 6.7, 7.0, 7.3, 7.7, 8.1],
        "Price": [13.5, 16.0, 18.2, 20.5, 21.8, 24.0, 27.5, 31.0, 34.5, 39.0, 44.0, 48.5]
    })

X_train, X_test, y_train, y_test = train_test_split(df_b[["RM"]], df_b["Price"], test_size=0.2, random_state=42)
ridge = Ridge(alpha=1.0).fit(X_train, y_train)
lasso = Lasso(alpha=0.1).fit(X_train, y_train)

print(f"Ridge -> R2: {r2_score(y_test, ridge.predict(X_test)):.4f}, Price(5 rooms): {ridge.predict([[5]])[0]:.2f}")
print(f"Lasso -> R2: {r2_score(y_test, lasso.predict(X_test)):.4f}, Price(5 rooms): {lasso.predict([[5]])[0]:.2f}")

plt.scatter(df_b["RM"], df_b["Price"], color="blue", label="Actual")
plt.plot(df_b["RM"], ridge.predict(df_b[["RM"]]), color="red", label="Ridge Line")
plt.xlabel("RM")
plt.ylabel("Price")
plt.legend()
plt.show()

# %%
# Q.2: Decision Tree - Play Tennis
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier, export_text

tennis = pd.DataFrame({
    "Outlook":  ["Sunny","Sunny","Overcast","Rain","Rain","Rain","Overcast","Sunny","Sunny","Rain","Sunny","Overcast","Overcast","Rain"],
    "Temp":     ["Hot","Hot","Hot","Mild","Cool","Cool","Cool","Mild","Cool","Mild","Mild","Mild","Hot","Mild"],
    "Humidity": ["High","High","High","High","Normal","Normal","Normal","High","Normal","Normal","Normal","High","Normal","High"],
    "Wind":     ["Weak","Strong","Weak","Weak","Weak","Strong","Strong","Weak","Weak","Weak","Strong","Strong","Weak","Strong"],
    "Play":     ["No","No","Yes","Yes","Yes","No","Yes","No","Yes","Yes","Yes","Yes","Yes","No"]
})

df_t = tennis.apply(LabelEncoder().fit_transform)
dt = DecisionTreeClassifier(criterion="entropy", random_state=42).fit(df_t[["Outlook","Temp","Humidity","Wind"]], df_t["Play"])
print("Decision Tree Accuracy:", dt.score(df_t[["Outlook","Temp","Humidity","Wind"]], df_t["Play"]))
print(export_text(dt, feature_names=["Outlook", "Temp", "Humidity", "Wind"]))
