# %% [markdown]
# # ML Slip 26 (CS-605-MJP)
# - **Q.1:** Create KNN model on Indian diabetes database, predict diabetic (1) or not (0), and find optimal K.
# - **Q.2:** Apriori algorithm on groceries dataset (`min_support = 0.25`).

# %%
# Q.1: KNN on Indian Diabetes Dataset & Find Optimal Value of K
import os
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

if os.path.exists("diabetes.csv"):
    df_d = pd.read_csv("diabetes.csv").dropna()
    X = df_d.iloc[:, :-1].values
    y = df_d.iloc[:, -1].values
else:
    data = load_diabetes()
    X = data.data
    y = (data.target > data.target.mean()).astype(int)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

scores = []
k_range = range(1, 21)
for k in k_range:
    knn = KNeighborsClassifier(n_neighbors=k).fit(X_train_s, y_train)
    scores.append(accuracy_score(y_test, knn.predict(X_test_s)))

best_k = list(k_range)[scores.index(max(scores))]
print(f"Optimal K = {best_k} with Accuracy = {max(scores):.4f}")

best_knn = KNeighborsClassifier(n_neighbors=best_k).fit(X_train_s, y_train)
sample_pred = best_knn.predict([X_test_s[0]])[0]
print("New Patient Prediction:", "Diabetic (1)" if sample_pred == 1 else "Not Diabetic (0)")

plt.plot(list(k_range), scores, marker="o")
plt.xlabel("Value of K")
plt.ylabel("Accuracy")
plt.title("Finding Optimal K in KNN")
plt.grid(True)
plt.show()

# %%
# Q.2: Apriori Algorithm on Groceries Dataset (min_support = 0.25)
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules

if os.path.exists("groceries.csv"):
    with open("groceries.csv", "r") as f:
        transactions = [line.strip().split(",") for line in f if line.strip()]
else:
    transactions = [
        ["milk", "bread", "butter"],
        ["milk", "bread", "eggs"],
        ["milk", "butter", "jam"],
        ["bread", "butter", "cheese"],
        ["milk", "bread", "butter", "eggs"],
        ["bread", "jam"],
        ["milk", "bread"],
        ["milk", "eggs", "butter"],
    ]

te = TransactionEncoder()
df_basket = pd.DataFrame(te.fit(transactions).transform(transactions), columns=te.columns_)
freq = apriori(df_basket, min_support=0.25, use_colnames=True)
print("Frequent Itemsets:\n", freq)
print("\nRules:\n", association_rules(freq, metric="confidence", min_threshold=0.5)[["antecedents", "consequents", "support", "confidence"]])
