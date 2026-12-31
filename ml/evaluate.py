from pathlib import Path
import platform
import joblib
import pandas as pd
import sklearn
from sklearn.metrics import classification_report, confusion_matrix

folder = Path(__file__).parent
test = pd.read_csv(folder / "test.csv")
lines = [f"Seed: 42 | Python {platform.python_version()} | "
         f"scikit-learn {sklearn.__version__} | pandas {pd.__version__} | "
         f"joblib {joblib.__version__}",
         f"Test samples: {len(test)}"]

for name in ["baseline", "model"]:
    model = joblib.load(folder / f"{name}.joblib")
    pred = model.predict(test["text"])
    lines += [f"\n=== {name} ===",
              classification_report(test["label"], pred,
                                    digits=3, zero_division=0)]

labels = list(model.classes_)
lines.append(f"Confusion matrix {labels}:")
lines.append(str(confusion_matrix(test["label"], pred, labels=labels)))

lines.append("\n=== Wrong predictions ===")
for text, true, p in zip(test["text"], test["label"], pred):
    if true != p:
        lines.append(f"true={true} | predicted={p} | {text}")

report = "\n".join(lines)
print(report)
(folder / "evaluation.txt").write_text(report, encoding="utf-8")