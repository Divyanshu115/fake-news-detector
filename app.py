import os
import joblib
from flask import Flask, jsonify, render_template, request
from preprocess import clean_text

app = Flask(__name__)

MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.joblib")
if not os.path.exists(MODEL_PATH):
    raise SystemExit("model.joblib not found. Run: python train_model.py News.csv")

bundle = joblib.load(MODEL_PATH)
model, vectorizer = bundle["model"], bundle["vectorizer"]
vocab = vectorizer.get_feature_names_out()

MIN_WORDS = 15


@app.route("/")
def index():
    return render_template("index.html", min_words=MIN_WORDS)


@app.route("/predict", methods=["POST"])
def predict():
    payload = request.get_json(silent=True) or {}
    raw = (payload.get("text") or "").strip()
    cleaned = clean_text(raw)

    if len(cleaned.split()) < MIN_WORDS:
        return jsonify(error=f"Paste at least {MIN_WORDS} words of the article so the model has something to work with."), 400

    vec = vectorizer.transform([cleaned])
    proba = model.predict_proba(vec)[0]
    classes = list(model.classes_)
    p_real = float(proba[classes.index(1)])
    is_real = p_real >= 0.5

    # Words that pushed the score toward the verdict (tf-idf weight x coefficient)
    row = vec.tocoo()
    contrib = [(vocab[c], float(v) * float(model.coef_[0][c])) for c, v in zip(row.col, row.data)]
    contrib.sort(key=lambda x: x[1], reverse=is_real)
    drivers = [w for w, s in contrib if (s > 0) == is_real][:8]

    return jsonify(
        label="real" if is_real else "fake",
        confidence=round((p_real if is_real else 1 - p_real) * 100, 1),
        drivers=drivers,
        words=len(raw.split()),
    )


if __name__ == "__main__":
    app.run(debug=False)
