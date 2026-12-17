Q.1 (q1.py):
1. Loads diabetes.csv, removes the Outcome label column, and scales features with StandardScaler.
2. Runs K-Means with 2 clusters (k=2) to group patients automatically without labels.
3. Prints how many records fall in each cluster and plots Glucose vs BMI colored by cluster.

Q.2 (q2.py):
1. Loads Salary_positions.csv and picks Level (x) and Salary (y).
2. Transforms Level into degree-4 polynomial features (x, x^2, x^3, x^4) because salary rises exponentially.
3. Fits LinearRegression on the polynomial features, predicts Level 6.5 salary, and plots the smooth curve.
