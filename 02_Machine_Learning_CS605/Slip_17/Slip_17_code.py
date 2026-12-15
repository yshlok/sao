# %% [markdown]
# # ML Slip 17 (CS-605-MJP)
# - **Q.1:** Implement Ensemble ML on Pima Indians Diabetes Database with Bagging (Random Forest), Boosting, Voting, and Stacking; compare results.
# - **Q.2:** Multiple Linear Regression for house price dataset.

# %%
# Q.1: Ensemble Methods (Bagging/RF, Boosting, Voting, Stacking) on Diabetes Dataset
import os
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier, AdaBoostClassifier, VotingClassifier, StackingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

if os.path.exists("diabetes.csv"):
    df = pd.read_csv("diabetes.csv").dropna()
    X = df.iloc[:, :-1]
    y = df.iloc[:, -1]
else:
    # Built-in diabetes features binarized as fallback if diabetes.csv is absent
    data = load_diabetes()
    X = data.data
    y = (data.target > data.target.mean()).astype(int)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

# 1. Bagging (Random Forest)
rf = RandomForestClassifier(n_estimators=50, random_state=42).fit(X_train_s, y_train)
acc_rf = accuracy_score(y_test, rf.predict(X_test_s))

# 2. Boosting (AdaBoost)
boost = AdaBoostClassifier(n_estimators=50, random_state=42).fit(X_train_s, y_train)
acc_boost = accuracy_score(y_test, boost.predict(X_test_s))

# 3. Voting Classifier
voting = VotingClassifier(
    estimators=[("lr", LogisticRegression()), ("dt", DecisionTreeClassifier()), ("svc", SVC(probability=True))],
    voting="soft"
).fit(X_train_s, y_train)
acc_vote = accuracy_score(y_test, voting.predict(X_test_s))

# 4. Stacking Classifier
stacking = StackingClassifier(
    estimators=[("rf", RandomForestClassifier(n_estimators=20, random_state=42)), ("svc", SVC(probability=True))],
    final_estimator=LogisticRegression()
).fit(X_train_s, y_train)
acc_stack = accuracy_score(y_test, stacking.predict(X_test_s))

results = {"Bagging (RF)": acc_rf, "Boosting (Ada)": acc_boost, "Voting": acc_vote, "Stacking": acc_stack}
for name, score in results.items():
    print(f"{name:15s}: {score:.4f}")

plt.bar(results.keys(), results.values(), color=["skyblue", "orange", "green", "purple"])
plt.ylabel("Accuracy")
plt.title("Ensemble Methods Comparison (Diabetes Dataset)")
plt.ylim(0, 1)
plt.show()

# %%
# Q.2: Multiple Linear Regression for House Price Dataset
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

df_h = pd.DataFrame({
    "Area":     [1000, 1200, 1500, 1800, 2000, 2200, 2500, 2800],
    "Bedrooms": [2, 2, 3, 3, 3, 4, 4, 4],
    "Age":      [10, 8, 5, 12, 3, 7, 2, 15],
    "Price":    [45, 55, 70, 78, 95, 105, 125, 118]
})
Xh_train, Xh_test, yh_train, yh_test = train_test_split(df_h[["Area", "Bedrooms", "Age"]], df_h["Price"], test_size=0.25, random_state=42)
mlr = LinearRegression().fit(Xh_train, yh_train)
print("Multiple Linear Regression R2:", r2_score(yh_test, mlr.predict(Xh_test)))
