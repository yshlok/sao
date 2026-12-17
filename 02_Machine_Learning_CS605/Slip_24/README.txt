Q.1 (q1.py):
1. Loads the UCI Banknote Authentication dataset (variance, skewness, curtosis, entropy -> genuine 0 or forged 1).
2. Splits data 80/20 into training and testing sets.
3. Trains a DecisionTreeClassifier (entropy) and prints test accuracy and confusion matrix.

Q.2 (q2.py):
1. Loads UniversalBank.csv, drops null rows and non-feature columns (ID, ZIP Code), keeping Personal Loan as target.
2. Splits 80/20 and scales features using StandardScaler (required for SVM distance margins).
3. Trains a Linear SVM (SVC with kernel='linear') and prints test accuracy and confusion matrix.
