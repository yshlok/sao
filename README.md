# CS-605-MJP: Machine Learning Practical — Complete Exam & Viva Cheat Sheet

**Exam:** Tomorrow (18 Dec 2026) | **Duration:** 3 Hours | **Marks:** 30 (`Q1 = 13`, `Q2 = 13`, `Viva = 4`) | **Tool:** Jupyter Notebook (Python)

---

## 1. Quick Jupyter Notebook & Lab Survival Tips
1. Open **Anaconda Navigator -> Jupyter Notebook** (or run `jupyter notebook` in Anaconda Prompt).
2. Inside each `Slip_XX/` folder you have:
   - `q1.py` & `q2.py` (plain copy-pasteable Python code with zero comments — copy straight into Jupyter Notebook cells and press **`Shift + Enter`**)
   - `README.txt` (displays automatically inside each slip folder on GitHub with a short 3–4 line explanation of Q1 and Q2)
3. **If `mlxtend` is missing (Slips 1, 22, 26):** Run `!pip install mlxtend` inside the first Jupyter cell.
4. **Always check the CSV file given in the exam lab!**
   - Run `df = pd.read_csv("filename.csv"); print(df.head()); print(df.columns)` in a quick cell first.
   - If a column is named `Level` vs `Position Level` or `Price` vs `price`, adjust the column string in `df[['...']]` (or use `df.iloc[:, :-1]` for all input columns and `df.iloc[:, -1]` for the last output column).
   - If `groceries.csv` has `Transaction, Item` columns instead of comma-separated basket rows, use:
     `bask = pd.get_dummies(df['Item']).groupby(df['Transaction']).max()`
   - If `fetch_openml(name='boston', ...)` has no internet in the lab, load the local `boston_houses.csv` with `pd.read_csv("boston_houses.csv")`.

---

## 2. Core ML Concepts (Learn These 5 Terms First!)
- **Supervised Learning:** Data has labeled answers (`y`).
  - **Regression** predicts a **number** (House Price, Salary, CO2).
  - **Classification** predicts a **category/class** (Diabetic 1/0, Survived 1/0, Iris species).
- **Unsupervised Learning:** Data has **no** target label (`y`). Finds hidden groups/patterns (K-Means, Agglomerative Clustering, PCA, Apriori).
- **`train_test_split(x, y, test_size=0.2)`:** Splits 80% data to train the model and 20% unseen data to test accuracy.
- **`fit()` vs `predict()` vs `transform()`:**
  - `fit(xtr, ytr)` = learn from training data.
  - `predict(xte)` = predict outputs for test/new data.
  - `fit_transform(xtr)` = compute scaling/encoding on train data AND apply it; on test data we ONLY call `transform(xte)` (so test data doesn't leak into training stats!).
- **Evaluation Metrics:**
  - **Regression:** **R² Score** (closer to `1.0` = better fit) and **MSE** (Mean Squared Error — closer to `0` = better).
  - **Classification:** **Accuracy** (% correct) and **Confusion Matrix** (`[[TN, FP], [FN, TP]]`).

---

## 3. All 16 ML Programs Explained (What to Say in Viva)

### Group A: Data Preprocessing & Visualization
1. **Null Value Removal (Slips 2, 14, 23):**
   - `df.isnull().sum()` counts missing (`NaN`) values per column.
   - `df.dropna()` removes rows containing any missing value. *(Alternative: `df.fillna(df.mean())` fills with mean.)*
2. **Iris Scatter Plot + Categorical to Numeric (Slips 1, 10):**
   - ML models only understand numbers, not text (`setosa`, `versicolor`, `virginica`).
   - `LabelEncoder().fit_transform(df['species'])` converts text categories into `0, 1, 2`.
   - `plt.scatter(x, y, c=...)` plots 2 features against each other colored by species.

---

### Group B: Regression (Predicting Numbers)
3. **Simple Linear Regression (Slips 2, 4, 7, 13, 16, 22):**
   - Formula: $y = mx + c$ (1 input feature `x`, e.g., Area or Level -> Price or Salary).
   - `LinearRegression()` finds the best straight line minimizing squared errors.
4. **Multiple Linear Regression (Slips 3, 5, 15, 17, 21, 27):**
   - Formula: $y = b_0 + b_1 x_1 + b_2 x_2 + \dots$ (2+ input features like Area, Bedrooms, Age -> Price; or EngineSize, Cylinders, Fuel -> CO2).
5. **Polynomial Linear Regression (Slips 6, 11, 12, 18, 19, 23, 25, 27):**
   - Used when data follows a **curve**, not a straight line (like `Salary_positions.csv` where Level 10 CEO jumps to 1,000,000!).
   - `PolynomialFeatures(degree=4)` creates $x, x^2, x^3, x^4$ columns, then `LinearRegression()` fits a smooth curve.
   - **Why Polynomial beats Simple Linear on Salary (Slips 12, 19, 23, 27):** Polynomial R² is ~`0.997` vs Simple Linear R² ~`0.669`.
6. **Ridge & Lasso Regression (Slips 9, 20):**
   - Regularized linear regression used to prevent **overfitting** by penalizing large weights (`alpha` controls penalty strength).
   - **Ridge (L2 penalty):** Shrinks coefficients close to zero (keeps all features).
   - **Lasso (L1 penalty):** Can shrink less important coefficients to **exact zero** (acts as feature selection).

---

### Group C: Classification (Predicting Categories)
7. **Logistic Regression (Slip 3 — `crash.csv`):**
   - Despite the name "Regression", it is a **classification** algorithm! Uses the **Sigmoid** curve to output probability `0` to `1` -> classifies `Survived` (`1` or `0`) from `Age` and `Speed`.
8. **K-Nearest Neighbors — KNN (Slips 5, 12, 26):**
   - Lazy learner (no training math upfront). Classifies a new point by checking the **K nearest neighbors** (Euclidean distance) and taking a majority vote.
   - **Finding Optimal K (Slip 26):** Loop `k = 1..20` and pick the `k` with highest test accuracy. Small `k` overfits (noisy); huge `k` underfits.
   - Always use `StandardScaler()` on datasets like Diabetes because features have different ranges (Glucose ~150 vs Pedigree ~0.5).
9. **Naive Bayes (Slips 7, 8, 19, 28):**
   - Based on **Bayes' Theorem**; called "Naive" because it assumes all input features are **independent** of each other.
   - **`GaussianNB` (Slips 7, 19):** Used for Weather/Tennis tabular data after `LabelEncoder`.
   - **`MultinomialNB` (Slips 8, 28):** Used for **text classification** (`20 Newsgroups`) after `CountVectorizer` converts text into word-frequency counts.
10. **Decision Tree (Slips 8, 11, 20, 24):**
    - Splits data into a tree of `if-else` rules using **Entropy / Information Gain** (or Gini Impurity) to pick the best splitting feature at each node.
    - Used for **Play Tennis (Slips 8, 20)** and **Banknote Authentication (Slips 11, 24)** (`0 = Genuine`, `1 = Forged`).
11. **Support Vector Machine — SVM (Slips 9, 21, 24, 28):**
    - Finds the optimal separating **hyperplane** with the **maximum margin** between classes. Always scale features with `StandardScaler()`.
    - **Kernels (Slip 28):** `'linear'` (straight line), `'poly'` (curved), `'rbf'` (radial basis — best default for non-linear data), `'sigmoid'`.

---

### Group D: Clustering, PCA, Association Rules & Ensembles
12. **K-Means Clustering (Slips 4, 6, 18, 29):**
    - Unsupervised! Groups data into `K` clusters around `K` centroids by minimizing distance (**WCSS / inertia**).
    - **Elbow Method:** Plot WCSS for `K = 1..10`; pick `K` where the curve bends like an elbow.
    - **Silhouette Score (Slip 29):** Ranges `-1` to `+1`; higher (near `+1`) means better separated clusters.
13. **Agglomerative Hierarchical Clustering (Slip 2):**
    - **Bottom-up** clustering: starts with every point as its own cluster and merges closest pairs step-by-step.
    - Visualized as a tree diagram called a **Dendrogram** (`linkage(..., method='ward')`).
14. **Principal Component Analysis — PCA (Slips 10, 29):**
    - Dimensionality reduction: compresses 4 Iris features (`4D`) into 2 uncorrelated **Principal Components (`2D`)** while preserving maximum variance (`explained_variance_ratio_`). Always run `StandardScaler()` before PCA!
15. **Apriori Algorithm (Slips 1, 22, 26):**
    - Market Basket Analysis to find which grocery items are bought together (`min_support = 0.25`).
    - **Support(A):** Fraction of transactions containing A.
    - **Confidence(A → B):** Probability B is bought when A is bought.
    - **Lift(A → B):** `> 1` means A and B are positively associated (bought together more than random chance).
16. **Ensemble Learning (Slip 17 — Diabetes):**
    - Combines multiple models to beat any single model:
      - **Bagging (Random Forest):** Many Decision Trees trained in **parallel** on random subsets -> reduces variance.
      - **Boosting (AdaBoost):** Weak trees trained **sequentially**, each fixing errors of the previous one -> reduces bias.
      - **Voting:** Combines predictions of different models (`LR`, `RF`, `KNN`) by majority vote.
      - **Stacking:** Uses a meta-model (`LogisticRegression`) to learn how to combine base model predictions.

---

### Group E: Neural Networks & Deep Learning (Keras / TensorFlow)
17. **Two-Layer NN / ANN (Slips 15, 16, 25):**
    - Hidden layers use **`ReLU`** ($\max(0, x)$) — fast and avoids vanishing gradient.
    - Binary output layer uses **`Sigmoid`** (outputs probability `0..1`) with loss **`binary_crossentropy`**.
18. **CNN on MNIST (Slip 14):**
    - Convolutional Neural Network for **images** (`28x28x1` grayscale digits `0..9`):
      - `Conv2D` extracts edges/features -> `MaxPooling2D` shrinks size -> `Flatten` converts 2D to 1D -> `Dense(10, softmax)` predicts digit `0..9` (`sparse_categorical_crossentropy`).
19. **RNN / SimpleRNN on Google Stock Price (Slip 13):**
    - Recurrent Neural Network for **time-series / sequential data**: uses past 60 days (`MinMaxScaler` `0..1`) to predict next day's price and check if trend is `Increasing` or `Decreasing`.

---

## 4. All 29 Slips Quick Index
| Slip | Q.1 | Q.2 |
|---|---|---|
| **01** | Apriori Groceries (`min_support=0.25`) | Iris Scatter Plot + LabelEncoder |
| **02** | Simple Linear Reg House Price (remove nulls) | Agglomerative Clustering Wholesale |
| **03** | Multiple Linear Reg House Price | Logistic Regression `crash.csv` |
| **04** | K-Means `Mall_Customers.csv` | Simple Linear Reg House Price |
| **05** | Multiple Linear Reg `FuelConsumption.csv` | KNN on Iris |
| **06** | Polynomial Reg Boston Housing | K-Means Employees Income (drop nulls) |
| **07** | Simple Linear Reg `Salary_positions.csv` (11,12) | Naive Bayes Weather |
| **08** | Multinomial NB 20 Newsgroups | Decision Tree Play Tennis |
| **09** | Ridge & Lasso `boston_houses.csv` (RM, 5 rooms) | Linear SVM `UniversalBank.csv` |
| **10** | PCA on Iris | Iris Scatter Plot + LabelEncoder |
| **11** | Polynomial Reg Boston Housing | Decision Tree Banknote Auth |
| **12** | KNN on Iris | Simple vs Poly Reg `Salary_positions.csv` |
| **13** | RNN Google Stock Price Trend | Simple Linear Reg House Price |
| **14** | CNN on MNIST Digits | Find & Remove Nulls (Own Dataset) |
| **15** | ANN House Price Above/Below Avg | Multiple Linear Reg House Price |
| **16** | 2-Layer NN (ReLU + Sigmoid) | Simple Linear Reg Boston Housing |
| **17** | Ensemble (RF, Boost, Voting, Stack) Diabetes | Multiple Linear Reg House Price |
| **18** | K-Means on Diabetes | Polynomial Reg `Salary_positions.csv` |
| **19** | Simple vs Poly Reg `Salary_positions.csv` | Naive Bayes Weather |
| **20** | Ridge & Lasso `boston_houses.csv` | Decision Tree Play Tennis |
| **21** | Multiple Linear Reg House Price | Linear SVM `UniversalBank.csv` |
| **22** | Simple Linear Reg House Price | Apriori Groceries (`min_support=0.25`) |
| **23** | Simple vs Poly Reg `Salary_positions.csv` | Find & Remove Nulls |
| **24** | Decision Tree Banknote Auth | Linear SVM `UniversalBank.csv` |
| **25** | Polynomial Reg House Price | 2-Layer NN (ReLU + Sigmoid) |
| **26** | KNN Diabetes (Optimal K) | Apriori Groceries (`min_support=0.25`) |
| **27** | Multiple Linear Reg House Price | Simple vs Poly Reg `Salary_positions.csv` |
| **28** | Multinomial NB 20 Newsgroups | SVM Iris (All Kernels + Predict) |
| **29** | PCA Iris (4D->2D + Predict) | K-Means Employees (Elbow + Silhouette) |

---

## 5. Top 20 Viva Questions (Fast Revision)
1. **Supervised vs Unsupervised?** Supervised has labels (Regression/Classification); Unsupervised has no labels (Clustering/PCA/Apriori).
2. **Overfitting vs Underfitting?** Overfitting memorizes training noise (high train acc, low test acc); Underfitting is too simple (low on both).
3. **Why `train_test_split`?** To evaluate how well the model generalizes on unseen data.
4. **Why `StandardScaler`?** Scales features to mean `0`, std `1` so large-number columns (like Income/Area) don't dominate distance-based algorithms (KNN, SVM, K-Means, PCA).
5. **Difference between `StandardScaler` and `MinMaxScaler`?** `StandardScaler` centers around mean 0 / std 1; `MinMaxScaler` squeezes values strictly into `[0, 1]` (used in RNN/images).
6. **Simple vs Multiple vs Polynomial Regression?** 1 feature line vs 2+ features hyperplane vs curved powers ($x^2, x^3$).
7. **Ridge vs Lasso?** Ridge (L2) shrinks weights near zero; Lasso (L1) can zero out weights completely (feature selection).
8. **Why is Logistic Regression used for classification?** It passes the linear output through a **Sigmoid** function to return probability between `0` and `1`.
9. **What is K in KNN and K-Means?** In **KNN**, K = number of nearest neighbors to vote; in **K-Means**, K = number of clusters to form.
10. **How do you pick K in K-Means?** Elbow method (look for bend in WCSS plot) and Silhouette Score (pick highest score near `1`).
11. **Why is Naive Bayes called "Naive"?** Because it naively assumes all input features are independent of one another.
12. **Entropy vs Gini in Decision Tree?** Both measure node impurity/disorder; Entropy uses $\log_2$, Gini is faster (no logs).
13. **What is a Kernel in SVM?** A mathematical function (`linear`, `poly`, `rbf`, `sigmoid`) that projects non-linear data into higher dimensions so a hyperplane can separate it.
14. **What is a Dendrogram?** A tree-like diagram showing hierarchical merges in Agglomerative Clustering.
15. **What is PCA?** Principal Component Analysis — reduces correlated features into fewer uncorrelated components keeping maximum variance.
16. **Support vs Confidence in Apriori?** Support = how often items appear overall; Confidence = how often B appears when A is bought.
17. **Bagging vs Boosting?** Bagging (Random Forest) trains trees in parallel independently; Boosting (AdaBoost) trains sequentially fixing past mistakes.
18. **ReLU vs Sigmoid vs Softmax?** ReLU ($\max(0,x)$) for hidden layers; Sigmoid (`0..1`) for binary output; Softmax (probabilities summing to 1) for multi-class output (like 10 digits in MNIST).
19. **CNN vs RNN?** CNN uses spatial filters (`Conv2D`) for images; RNN has memory loops for sequential/time-series data.
20. **What is an Epoch vs Batch Size?** 1 Epoch = 1 full pass over the entire training dataset; Batch Size = number of samples processed before updating weights once.
