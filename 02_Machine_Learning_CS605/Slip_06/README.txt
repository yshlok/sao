Q.1 (q1.py):
1. Loads the Boston Housing dataset via fetch_openml and picks RM (average rooms) to predict house Price.
2. Converts RM into polynomial features (1, RM, RM^2) with degree=2 so LinearRegression can fit a curve.
3. Splits 80/20, prints R2 score, predicts price for 6.5 rooms, and plots the red curved regression line.

Q.2 (q2.py):
1. Loads employees.csv, drops missing/null rows with dropna(), and extracts the Income column.
2. Scales Income using StandardScaler and runs K=1..10 to plot the Elbow graph (WCSS vs K).
3. Groups employees into 3 income clusters using K-Means, prints cluster assignments, and plots them.
