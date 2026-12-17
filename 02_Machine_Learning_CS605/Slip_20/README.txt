Q.1 (q1.py):
1. Loads boston_houses.csv taking only RM (rooms) and Price, then splits 80/20 into train and test sets.
2. Trains both Ridge (L2 penalty) and Lasso (L1 penalty) regression models to compare regularized fits.
3. Prints R2, MSE, and predicted price for a 5-room house from both models, and plots the Ridge regression line.

Q.2 (q2.py):
1. Creates the Play Tennis dataset (Outlook, Temp, Humidity, Wind -> Play Yes/No).
2. Converts text values into numbers using LabelEncoder.
3. Trains a DecisionTreeClassifier using criterion='entropy' (Information Gain), predicts a test day, and draws the decision tree.
