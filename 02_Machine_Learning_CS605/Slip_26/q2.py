import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules

df = pd.read_csv("groceries.csv", header=None)
tx = [[str(i) for i in row if pd.notna(i)] for row in df.values]

te = TransactionEncoder()
arr = te.fit(tx).transform(tx)
bask = pd.DataFrame(arr, columns=te.columns_)

freq = apriori(bask, min_support=0.25, use_colnames=True)
print(freq)

rules = association_rules(freq, metric="confidence", min_threshold=0.5)
print(rules[['antecedents', 'consequents', 'support', 'confidence']])
