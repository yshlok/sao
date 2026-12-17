Q.1 (q1.py):
1. Creates a house DataFrame with Area, Bedrooms, Bathrooms as inputs (x) and Price as output (y).
2. Splits data into 80% train and 20% test using train_test_split.
3. Fits Multiple Linear Regression, prints R2 score and MSE, and predicts the price for a 2600 sq.ft, 4-bed, 3-bath house.

Q.2 (q2.py):
1. Loads UniversalBank.csv, drops null rows and non-feature columns (ID, ZIP Code), keeping Personal Loan as target.
2. Splits 80/20 and scales features using StandardScaler (required for SVM distance margins).
3. Trains a Linear SVM (SVC with kernel='linear') and prints test accuracy and confusion matrix.
