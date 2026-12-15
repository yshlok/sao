# %% [markdown]
# # ML Slip 22 (CS-605-MJP)
# - **Q.1:** Simple Linear Regression for predicting house price.
# - **Q.2:** Apriori algorithm on groceries dataset (`min_support = 0.25`).

# %%
# Q.1: Simple Linear Regression for House Price
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

df = pd.DataFrame({
    "Area_sqft": [800, 1000, 1200, 1500, 1800, 2000, 2300, 2600],
    "Price":     [40,  52,   60,   76,   92,   102,  118,  135]
})
lr = LinearRegression().fit(df[["Area_sqft"]], df["Price"])
print("Predicted Price for 1700 sqft:", lr.predict([[1700]])[0])

plt.scatter(df["Area_sqft"], df["Price"], color="blue")
plt.plot(df["Area_sqft"], lr.predict(df[["Area_sqft"]]), color="red")
plt.xlabel("Area (sqft)")
plt.ylabel("Price")
plt.title("Simple Linear Regression - House Price")
plt.show()

# %%
# Q.2: Apriori Algorithm on Groceries Dataset (min_support = 0.25)
import os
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
print("Frequent Itemsets (min_support=0.25):\n", freq)
print("\nAssociation Rules:\n", association_rules(freq, metric="confidence", min_threshold=0.5)[["antecedents", "consequents", "support", "confidence"]])
