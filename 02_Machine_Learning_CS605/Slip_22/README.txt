Q.1 (q1.py):
1. Loads house_price.csv, prints missing (null) counts with isnull().sum(), and removes null rows using dropna().
2. Takes Area as input (x) and Price as output (y), then splits 80% for training and 20% for testing.
3. Fits Simple Linear Regression (y = mx + c), prints MSE, R2 accuracy, and predicts price for 1500 sq.ft.
4. Plots actual house points and the red fitted regression line.

Q.2 (q2.py):
1. Reads each grocery basket row from groceries.csv and drops empty cells.
2. Uses TransactionEncoder to convert item lists into a True/False table (one-hot matrix).
3. Runs apriori() with min_support=0.25 to find items that appear together in at least 25% of bills.
4. Generates association_rules() showing which items lead to buying other items (support & confidence).
