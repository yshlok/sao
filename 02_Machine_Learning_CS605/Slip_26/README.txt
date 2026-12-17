Q.1 (q1.py):
1. Loads diabetes.csv, splits 80/20, and scales features using StandardScaler.
2. Loops k from 1 to 20, training KNeighborsClassifier for each k to find which value gives highest test accuracy.
3. Uses the optimal k to predict whether a new patient is diabetic (1) or not (0).

Q.2 (q2.py):
1. Reads each grocery basket row from groceries.csv and drops empty cells.
2. Uses TransactionEncoder to convert item lists into a True/False table (one-hot matrix).
3. Runs apriori() with min_support=0.25 to find items that appear together in at least 25% of bills.
4. Generates association_rules() showing which items lead to buying other items (support & confidence).
