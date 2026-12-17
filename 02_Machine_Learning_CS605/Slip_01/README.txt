Q.1 (q1.py):
1. Reads each grocery basket row from groceries.csv and drops empty cells.
2. Uses TransactionEncoder to convert item lists into a True/False table (one-hot matrix).
3. Runs apriori() with min_support=0.25 to find items that appear together in at least 25% of bills.
4. Generates association_rules() showing which items lead to buying other items (support & confidence).

Q.2 (q2.py):
1. Loads the built-in Iris flower dataset (4 measurements + flower name) into a DataFrame.
2. Uses LabelEncoder to convert text species names (setosa, versicolor, virginica) into numbers (0, 1, 2).
3. Draws a scatter plot of sepal length vs petal length where each point color represents the numeric flower class.
