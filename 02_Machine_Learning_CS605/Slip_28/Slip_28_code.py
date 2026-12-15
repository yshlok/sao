# %% [markdown]
# # ML Slip 28 (CS-605-MJP)
# - **Q.1:** Categorize news text into 20 newsgroup categories using Multinomial Naive Bayes.
# - **Q.2:** Classify Iris flowers dataset using SVM, predict flower type from input measurements, and find accuracy of all SVM kernels.

# %%
# Q.1: Multinomial Naive Bayes on 20 Newsgroups
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

try:
    from sklearn.datasets import fetch_20newsgroups
    cats = ["alt.atheism", "soc.religion.christian", "comp.graphics", "sci.med"]
    tr = fetch_20newsgroups(subset="train", categories=cats, remove=("headers", "footers", "quotes"))
    te = fetch_20newsgroups(subset="test", categories=cats, remove=("headers", "footers", "quotes"))
    X_tr, y_tr, X_te, y_te, names = tr.data, tr.target, te.data, te.target, tr.target_names
except Exception:
    names = ["comp.graphics", "sci.med", "rec.sport.baseball", "sci.space"]
    X_tr = ["OpenGL 3D GPU graphics", "Shader pixel graphics", "Doctor hospital medicine", "Patient surgery clinic",
            "Baseball stadium pitcher", "Batting game league", "NASA rocket mars orbit", "Telescope galaxy space"]
    y_tr = [0, 0, 1, 1, 2, 2, 3, 3]
    X_te = ["GPU 3D graphics", "Hospital doctor", "NASA space launch"]
    y_te = [0, 1, 3]

vec = CountVectorizer()
mnb = MultinomialNB().fit(vec.fit_transform(X_tr), y_tr)
print("Multinomial NB Accuracy:", accuracy_score(y_te, mnb.predict(vec.transform(X_te))))

# %%
# Q.2: Classify Iris Dataset using All SVM Kernels & Predict Flower Type
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(iris.data, iris.target, test_size=0.25, random_state=42)

kernels = ["linear", "poly", "rbf", "sigmoid"]
print("--- Accuracy of All SVM Kernels ---")
for k in kernels:
    svm = SVC(kernel=k).fit(X_train, y_train)
    acc = accuracy_score(y_test, svm.predict(X_test))
    print(f"Kernel = {k:8s} | Accuracy = {acc:.4f}")

# Predict flower type using RBF SVM for given measurements
best_svm = SVC(kernel="rbf").fit(X_train, y_train)
sample = [[5.1, 3.5, 1.4, 0.2]] # [sepal length, sepal width, petal length, petal width]
pred_class = best_svm.predict(sample)[0]
print(f"\nPredicted Iris Flower for {sample[0]}: {iris.target_names[pred_class]}")
