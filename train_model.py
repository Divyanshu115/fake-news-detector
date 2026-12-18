import sys
import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from preprocess import clean_text

csv_path = sys.argv[1] if len(sys.argv) > 1 else "News.csv"
data = pd.read_csv(csv_path, index_col=0)
data = data[["text", "class"]].dropna().sample(frac=1, random_state=42)

print("Cleaning text...")
data["text"] = data["text"].map(clean_text)

x_train, x_test, y_train, y_test = train_test_split(
    data["text"], data["class"], test_size=0.25, random_state=42
)

vectorizer = TfidfVectorizer()
x_train_v = vectorizer.fit_transform(x_train)
x_test_v = vectorizer.transform(x_test)

model = LogisticRegression(max_iter=1000)
model.fit(x_train_v, y_train)

print("Train accuracy:", accuracy_score(y_train, model.predict(x_train_v)))
print("Test accuracy: ", accuracy_score(y_test, model.predict(x_test_v)))

joblib.dump({"model": model, "vectorizer": vectorizer}, "model.joblib")
print("Saved model.joblib")
