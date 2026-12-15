# %% [markdown]
# # ML Slip 1 (CS-605-MJP)
# - **Q.1:** Use Apriori algorithm on groceries dataset to find which items are bought together (`min_support = 0.25`).
# - **Q.2:** Scatter Plot for Iris Dataset + convert categorical values into numeric format.

# %%
# Q.1: Apriori Algorithm on Groceries Dataset (min_support = 0.25)
import os
import pandas as pd

# Try loading groceries.csv if present in lab folder, else use sample transactions
if os.path.exists("groceries.csv"):
    with open("groceries.csv", "r") as f:
        transactions = [line.strip().split(",") for line in f if line.strip()]
    print("Loaded groceries.csv")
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
    print("Using built-in sample groceries dataset")

from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules

te = TransactionEncoder()
te_array = te.fit(transactions).transform(transactions)
df_basket = pd.DataFrame(te_array, columns=te.columns_)

# Find frequent itemsets with minimum support = 0.25
frequent_items = apriori(df_basket, min_support=0.25, use_colnames=True)
print("\nFrequent Itemsets (min_support = 0.25):")
print(frequent_items)

# Generate association rules
rules = association_rules(frequent_items, metric="confidence", min_threshold=0.5)
print("\nItems Bought Together (Association Rules):")
print(rules[["antecedents", "consequents", "support", "confidence", "lift"]])

# %%
# Q.2: Scatter Plot for Iris Dataset + Convert Categorical Values to Numeric
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.preprocessing import LabelEncoder

iris = load_iris()
df_iris = pd.DataFrame(iris.data, columns=iris.feature_names)
# Add categorical species names
df_iris["species"] = [iris.target_names[i] for i in iris.target]
print("Before encoding:\n", df_iris.head())

# Convert categorical 'species' into numeric format (0, 1, 2)
le = LabelEncoder()
df_iris["species_num"] = le.fit_transform(df_iris["species"])
print("\nAfter converting categorical to numeric:\n", df_iris[["species", "species_num"]].drop_duplicates())

# Scatter plot
plt.figure(figsize=(7, 5))
scatter = plt.scatter(
    df_iris["sepal length (cm)"],
    df_iris["petal length (cm)"],
    c=df_iris["species_num"],
    cmap="viridis",
    edgecolor="k"
)
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Petal Length (cm)")
plt.title("Iris Dataset Scatter Plot (0=Setosa, 1=Versicolor, 2=Virginica)")
plt.colorbar(scatter, label="Species (Numeric)")
plt.grid(True)
plt.show()
