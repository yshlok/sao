Q.1 (q1.py):
1. Loads house_price.csv and removes any missing rows with dropna().
2. Uses all feature columns (Area, Bedrooms, etc.) as input x and Price as output y, splitting 80/20 into train and test.
3. Trains Multiple Linear Regression, prints R2 score and MSE error, and outputs predicted prices for the test set.

Q.2 (q2.py):
1. Loads Salary_positions.csv and fits both Simple Linear Regression and degree-4 Polynomial Regression.
2. Compares R2 scores of both models (Polynomial R2 ~0.99 fits the curved salary jump much better than Linear ~0.67).
3. Predicts salaries for Level 11 and Level 12 using the accurate Polynomial model and plots both lines together.
