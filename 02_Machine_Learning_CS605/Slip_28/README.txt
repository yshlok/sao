Q.1 (q1.py):
1. Loads the 20 Newsgroups text dataset and splits it into 80% train and 20% test sets.
2. Uses CountVectorizer (removing English stop words) to convert news articles into word-count vectors.
3. Trains MultinomialNB (best Naive Bayes for text counts), prints accuracy, and predicts the category of a sample sentence.

Q.2 (q2.py):
1. Loads Iris, splits 80/20, and scales features using StandardScaler.
2. Loops over all 4 SVM kernels (linear, poly, rbf, sigmoid) and prints the accuracy of each kernel.
3. Trains an RBF kernel SVM to predict the flower species for [5.1, 3.5, 1.4, 0.2].
