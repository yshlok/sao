Q.1 (q1.py):
1. Loads the 20 Newsgroups text dataset and splits it into 80% train and 20% test sets.
2. Uses CountVectorizer (removing English stop words) to convert news articles into word-count vectors.
3. Trains MultinomialNB (best Naive Bayes for text counts), prints accuracy, and predicts the category of a sample sentence.

Q.2 (q2.py):
1. Creates the Play Tennis dataset (Outlook, Temp, Humidity, Wind -> Play Yes/No).
2. Converts text values into numbers using LabelEncoder.
3. Trains a DecisionTreeClassifier using criterion='entropy' (Information Gain), predicts a test day, and draws the decision tree.
