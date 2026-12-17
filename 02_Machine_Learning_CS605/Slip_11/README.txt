Q.1 (q1.py):
1. Loads the Boston Housing dataset via fetch_openml and picks RM (average rooms) to predict house Price.
2. Converts RM into polynomial features (1, RM, RM^2) with degree=2 so LinearRegression can fit a curve.
3. Splits 80/20, prints R2 score, predicts price for 6.5 rooms, and plots the red curved regression line.

Q.2 (q2.py):
1. Loads the UCI Banknote Authentication dataset (variance, skewness, curtosis, entropy -> genuine 0 or forged 1).
2. Splits data 80/20 into training and testing sets.
3. Trains a DecisionTreeClassifier (entropy) and prints test accuracy and confusion matrix.
