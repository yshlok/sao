Q.1 (q1.py):
1. Loads house_price.csv, prints missing (null) counts with isnull().sum(), and removes null rows using dropna().
2. Takes Area as input (x) and Price as output (y), then splits 80% for training and 20% for testing.
3. Fits Simple Linear Regression (y = mx + c), prints MSE, R2 accuracy, and predicts price for 1500 sq.ft.
4. Plots actual house points and the red fitted regression line.

Q.2 (q2.py):
1. Loads Wholesale customers data.csv and takes annual spending columns (Fresh, Milk, Grocery, etc.).
2. Scales values using StandardScaler so large numbers do not dominate distance calculations.
3. Plots a Dendrogram (tree diagram) using Ward linkage to visualize how customers merge into groups.
4. Runs AgglomerativeClustering (3 clusters) and prints a Region vs Cluster table showing client spending groups per region.
