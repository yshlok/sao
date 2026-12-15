# %% [markdown]
# # ML Slip 24 (CS-605-MJP)
# - **Q.1:** Decision Tree classifier model on Banknote Authentication UCI dataset.
# - **Q.2:** Linear SVM using `UniversalBank.csv`.

# %%
# Q.1: Decision Tree Classifier on Banknote Authentication Dataset
import os
import pandas as pd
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

X_train, X_test, y_train, y_test = train_test_split(banknote.iloc[:, :-1], banknote.iloc[:, -1], test_size=0.25, random_state=42)
dt = DecisionTreeClassifier(random_state=42).fit(X_train, y_train)
print("Banknote Decision Tree Accuracy:", accuracy_score(y_test, dt.predict(X_test)))
print("Confusion Matrix:\n", confusion_matrix(y_test, dt.predict(X_test)))

# %%
# Q.2: Linear SVM using UniversalBank.csv
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

if os.path.exists("UniversalBank.csv"):
    bank = pd.read_csv("UniversalBank.csv").dropna().drop(columns=["ID", "ZIP Code"], errors="ignore")
else:
    bank = pd.DataFrame({
        "Age": [25, 45, 35, 50, 23, 52, 40, 30, 48, 28, 55, 33],
        "Income": [49, 134, 11, 160, 45, 180, 95, 30, 145, 55, 190, 42],
        "CCAvg": [1.6, 4.5, 1.0, 5.2, 1.2, 6.0, 3.1, 0.8, 4.8, 1.5, 6.5, 1.1],
        "Education": [1, 3, 1, 3, 2, 3, 2, 1, 3, 1, 3, 2],
        "Personal Loan": [0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0]
    })

Xb_train, Xb_test, yb_train, yb_test = train_test_split(bank.drop(columns=["Personal Loan"]), bank["Personal Loan"], test_size=0.25, random_state=42)
scaler = StandardScaler()
svm = SVC(kernel="linear").fit(scaler.fit_transform(Xb_train), yb_train)
print("Linear SVM Accuracy:", accuracy_score(yb_test, svm.predict(scaler.transform(Xb_test))))
