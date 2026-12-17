Q.1 (q1.py):
1. Loads Iris (4 features) and standardizes them with StandardScaler so all features have equal scale.
2. Uses PCA(n_components=2) to compress 4D data down to 2 Principal Components (PC1 & PC2).
3. Prints explained variance ratio (how much information is kept) and plots the 2D scatter graph colored by flower class.

Q.2 (q2.py):
1. Loads the built-in Iris flower dataset (4 measurements + flower name) into a DataFrame.
2. Uses LabelEncoder to convert text species names (setosa, versicolor, virginica) into numbers (0, 1, 2).
3. Draws a scatter plot of sepal length vs petal length where each point color represents the numeric flower class.
