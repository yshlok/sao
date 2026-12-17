Q.1 (q1.py):
1. Loads Salary_positions.csv and fits both Simple Linear Regression and degree-4 Polynomial Regression.
2. Compares R2 scores of both models (Polynomial R2 ~0.99 fits the curved salary jump much better than Linear ~0.67).
3. Predicts salaries for Level 11 and Level 12 using the accurate Polynomial model and plots both lines together.

Q.2 (q2.py):
1. Creates a small custom DataFrame containing intentional missing (np.nan) values in Age and Salary.
2. Uses df.isnull().sum() to count and display how many null values exist in each column.
3. Removes every row containing a null value using df.dropna() and prints the cleaned dataset.
