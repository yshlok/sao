from sklearn.datasets import fetch_20newsgroups
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

news = fetch_20newsgroups(subset='all')
xtr, xte, ytr, yte = train_test_split(news.data, news.target, test_size=0.2, random_state=42)

vec = CountVectorizer(stop_words='english')
xtr_v = vec.fit_transform(xtr)
xte_v = vec.transform(xte)

nb = MultinomialNB()
nb.fit(xtr_v, ytr)
yp = nb.predict(xte_v)
print("acc:", accuracy_score(yte, yp))

t = ["New graphics card for 3D rendering"]
p = nb.predict(vec.transform(t))
print("cat:", news.target_names[p[0]])
