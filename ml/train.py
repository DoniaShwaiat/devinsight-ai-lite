from pathlib import Path
import joblib
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score
from sklearn.pipeline import Pipeline

SEED = 42
folder = Path(__file__).parent
train = pd.read_csv(folder / "train.csv")
dev = pd.read_csv(folder / "dev.csv")

def score(model):
    return f1_score(dev["label"], model.predict(dev["text"]), average="macro")

baseline = DummyClassifier(strategy="most_frequent")
baseline.fit(train["text"], train["label"])
print("Baseline dev F1:", round(score(baseline), 3))

best, best_score = None, -1
for c in [0.1, 1, 10]:
    model = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2))),
        ("clf", LogisticRegression(C=c, max_iter=1000, random_state=SEED)),
    ])
    model.fit(train["text"], train["label"])
    s = score(model)
    print(f"C={c} dev F1: {s:.3f}")
    if s > best_score:
        best, best_score = model, s

joblib.dump(best, folder / "model.joblib")
joblib.dump(baseline, folder / "baseline.joblib")
print("Saved. Best C:", best.named_steps["clf"].C)