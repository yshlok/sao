Q.1 (q1.py):
1. Loads Salary_positions.csv and fits both Simple Linear Regression and degree-4 Polynomial Regression.
2. Compares R2 scores of both models (Polynomial R2 ~0.99 fits the curved salary jump much better than Linear ~0.67).
3. Predicts salaries for Level 11 and Level 12 using the accurate Polynomial model and plots both lines together.

Q.2 (q2.py):
1. Creates the Weather Forecast dataset (Outlook, Temp, Humidity, Windy -> Play Yes/No).
2. Encodes all text labels into numbers using LabelEncoder so Naive Bayes can process them.
3. Splits 80/20, trains GaussianNB (Bayes theorem), prints accuracy, and predicts Play for a sample weather condition.
