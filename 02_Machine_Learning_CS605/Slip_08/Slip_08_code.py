# %% [markdown]
# # ML Slip 8 (CS-605-MJP)
# - **Q.1:** Categorize news text into one of 20 newsgroup categories using Multinomial Naive Bayes.
# - **Q.2:** Implement Decision Tree whether or not to play Tennis.

# %%
# Q.1: Text Classification using Multinomial Naive Bayes (20 Newsgroups)
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

try:
    from sklearn.datasets import fetch_20newsgroups
    categories = ["alt.atheism", "soc.religion.christian", "comp.graphics", "sci.med"]
    train_data = fetch_20newsgroups(subset="train", categories=categories, remove=("headers", "footers", "quotes"))
    test_data = fetch_20newsgroups(subset="test", categories=categories, remove=("headers", "footers", "quotes"))
    X_train_txt, y_train_txt = train_data.data, train_data.target
    X_test_txt, y_test_txt = test_data.data, test_data.target
    target_names = train_data.target_names
except Exception:
    # Offline fallback if internet is unavailable in exam lab
    target_names = ["comp.graphics", "sci.med", "rec.sport.baseball", "sci.space"]
    X_train_txt = [
        "OpenGL 3D rendering GPU graphics card",
        "Computer graphics image pixels shader",
        "Doctor medicine hospital patient treatment",
        "Medical diagnosis surgery clinical drug",
        "Baseball pitcher home run stadium game",
        "Team batting score baseball league",
        "NASA rocket launch orbit mars space",
        "Telescope galaxy planet astronaut space"
    ]
    y_train_txt = [0, 0, 1, 1, 2, 2, 3, 3]
    X_test_txt = ["GPU rendering 3D graphics", "Hospital doctor medical care", "NASA space rocket"]
    y_test_txt = [0, 1, 3]

vec = CountVectorizer()
X_train_counts = vec.fit_transform(X_train_txt)
X_test_counts = vec.transform(X_test_txt)

mnb = MultinomialNB()
mnb.fit(X_train_counts, y_train_txt)
y_pred = mnb.predict(X_test_counts)

print("Multinomial NB Accuracy:", accuracy_score(y_test_txt, y_pred))

sample_news = ["The new GPU accelerates 3D graphics rendering", "A new vaccine was tested at the medical hospital"]
preds = mnb.predict(vec.transform(sample_news))
for text, p in zip(sample_news, preds):
    print(f"Text: '{text}' -> Category: {target_names[p]}")

# %%
# Q.2: Decision Tree to Play Tennis or Not
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier, export_text

tennis = pd.DataFrame({
    "Outlook":  ["Sunny","Sunny","Overcast","Rain","Rain","Rain","Overcast","Sunny","Sunny","Rain","Sunny","Overcast","Overcast","Rain"],
    "Temp":     ["Hot","Hot","Hot","Mild","Cool","Cool","Cool","Mild","Cool","Mild","Mild","Mild","Hot","Mild"],
    "Humidity": ["High","High","High","High","Normal","Normal","Normal","High","Normal","Normal","Normal","High","Normal","High"],
    "Wind":     ["Weak","Strong","Weak","Weak","Weak","Strong","Strong","Weak","Weak","Weak","Strong","Strong","Weak","Strong"],
    "Play":     ["No","No","Yes","Yes","Yes","No","Yes","No","Yes","Yes","Yes","Yes","Yes","No"]
})

encoders = {}
df_t = tennis.copy()
for col in df_t.columns:
    le = LabelEncoder()
    df_t[col] = le.fit_transform(df_t[col])
    encoders[col] = le

X = df_t[["Outlook", "Temp", "Humidity", "Wind"]]
y = df_t["Play"]

dt = DecisionTreeClassifier(criterion="entropy", random_state=42)
dt.fit(X, y)
print("Decision Tree Accuracy:", dt.score(X, y))
print("\nDecision Tree Rules:\n", export_text(dt, feature_names=list(X.columns)))

test_day = pd.DataFrame([{
    "Outlook": encoders["Outlook"].transform(["Overcast"])[0],
    "Temp": encoders["Temp"].transform(["Mild"])[0],
    "Humidity": encoders["Humidity"].transform(["High"])[0],
    "Wind": encoders["Wind"].transform(["Weak"])[0],
}])
print("Play Tennis Prediction (Overcast, Mild, High, Weak):", encoders["Play"].inverse_transform(dt.predict(test_day))[0])
