import re
import nltk
from nltk.corpus import stopwords

try:
    STOP = set(stopwords.words("english"))
except LookupError:
    nltk.download("stopwords", quiet=True)
    STOP = set(stopwords.words("english"))


def clean_text(text):
    """Same cleaning is used for training and for live predictions."""
    text = re.sub(r"[^\w\s]", "", str(text))
    tokens = (w.lower() for w in text.split())
    return " ".join(t for t in tokens if t not in STOP)
