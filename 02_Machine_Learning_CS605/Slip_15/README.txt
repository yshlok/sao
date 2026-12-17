Q.1 (q1.py):
1. Creates a house dataset and labels each house as 1 (Above Average) or 0 (Below Average) compared to mean Price.
2. Scales Area and Bedrooms with StandardScaler and splits 80/20.
3. Trains a 3-layer ANN (8 ReLU -> 4 ReLU -> 1 Sigmoid) with binary_crossentropy loss and predicts for [2600, 4].

Q.2 (q2.py):
1. Creates a house DataFrame with Area, Bedrooms, Bathrooms as inputs (x) and Price as output (y).
2. Splits data into 80% train and 20% test using train_test_split.
3. Fits Multiple Linear Regression, prints R2 score and MSE, and predicts the price for a 2600 sq.ft, 4-bed, 3-bath house.
