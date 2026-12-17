Q.1 (q1.py):
1. Loads house_price.csv and removes any missing rows with dropna().
2. Uses all feature columns (Area, Bedrooms, etc.) as input x and Price as output y, splitting 80/20 into train and test.
3. Trains Multiple Linear Regression, prints R2 score and MSE error, and outputs predicted prices for the test set.

Q.2 (q2.py):
1. Loads crash.csv, removes null rows, and selects Age and Speed as inputs (x) and Survived (1 or 0) as target (y).
2. Splits data 80/20 and trains Logistic Regression (which uses the Sigmoid curve for binary classification).
3. Prints test accuracy and confusion matrix, then predicts whether a 30-year-old at 40 mph survives (1) or not (0).
