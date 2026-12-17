Q.1 (q1.py):
1. Loads Iris, scales all 4 features with StandardScaler, and compresses 4D data to 2D using PCA.
2. Splits the 2D PCA features 80/20, trains an RBF SVM classifier, and prints accuracy.
3. Transforms a new flower [5.1, 3.5, 1.4, 0.2] using the same scaler & PCA and predicts its species.

Q.2 (q2.py):
1. Loads employees.csv, drops missing rows, and scales Income using StandardScaler.
2. Loops K=2..10, computing both WCSS (for the Elbow plot) and Silhouette Score (to pick the clearest clusters).
3. Fits K-Means using the best K from Silhouette Score and prints employees with their assigned income cluster.
