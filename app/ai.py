"""The Week 05 classifier and a TF-IDF similarity search."""
import logging
from pathlib import Path

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Only load a model file that was trained by this project (ml/train.py).
MODEL_PATH = Path(__file__).resolve().parent.parent / "ml" / "model.joblib"


def load_model(path: Path = MODEL_PATH):
    try:
        return joblib.load(path)
    except Exception:  # the app still works without suggestions
        logging.exception("Category model could not be loaded")
        return None


def combine(title: str, description: str) -> str:
    return f"{title}. {description}"


def predict(model, title: str, description: str):
    if model is None:
        return None, None
    probabilities = model.predict_proba([combine(title, description)])[0]
    best = probabilities.argmax()
    return str(model.classes_[best]), round(float(probabilities[best]), 4)


def similarity_scores(text: str, others: list[str]) -> list[float]:
    if not others:
        return []
    try:
        matrix = TfidfVectorizer(stop_words="english").fit_transform([text, *others])
    except ValueError:  # no usable words
        return [0.0] * len(others)
    return [round(float(s), 3) for s in cosine_similarity(matrix[0], matrix[1:])[0]]
