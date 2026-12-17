Q.1 (q1.py):
1. Loads diabetes.csv, splits 80/20, and scales features with StandardScaler.
2. Trains 4 ensemble models: Bagging (RandomForest), Boosting (AdaBoost), Voting (LR+RF+KNN), and Stacking.
3. Prints test accuracy for all 4 methods side by side so you can compare which ensemble performs best.

Q.2 (q2.py):
1. Creates a house DataFrame with Area, Bedrooms, Bathrooms as inputs (x) and Price as output (y).
2. Splits data into 80% train and 20% test using train_test_split.
3. Fits Multiple Linear Regression, prints R2 score and MSE, and predicts the price for a 2600 sq.ft, 4-bed, 3-bath house.
