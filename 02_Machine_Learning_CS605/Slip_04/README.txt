Q.1 (q1.py):
1. Loads Mall_Customers.csv and extracts Annual Income and Spending Score columns.
2. Runs K-Means for K=1 to 10, saving WCSS (inertia) to plot the Elbow graph and find the ideal cluster count (5).
3. Fits K-Means with 5 clusters and plots each customer group in a different color with red 'X' centroids.

Q.2 (q2.py):
1. Loads house_price.csv, prints missing (null) counts with isnull().sum(), and removes null rows using dropna().
2. Takes Area as input (x) and Price as output (y), then splits 80% for training and 20% for testing.
3. Fits Simple Linear Regression (y = mx + c), prints MSE, R2 accuracy, and predicts price for 1500 sq.ft.
4. Plots actual house points and the red fitted regression line.
