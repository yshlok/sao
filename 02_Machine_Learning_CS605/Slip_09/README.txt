Q.1 (q1.py):
1. Loads boston_houses.csv taking only RM (rooms) and Price, then splits 80/20 into train and test sets.
2. Trains both Ridge (L2 penalty) and Lasso (L1 penalty) regression models to compare regularized fits.
3. Prints R2, MSE, and predicted price for a 5-room house from both models, and plots the Ridge regression line.

Q.2 (q2.py):
1. Loads UniversalBank.csv, drops null rows and non-feature columns (ID, ZIP Code), keeping Personal Loan as target.
2. Splits 80/20 and scales features using StandardScaler (required for SVM distance margins).
3. Trains a Linear SVM (SVC with kernel='linear') and prints test accuracy and confusion matrix.
