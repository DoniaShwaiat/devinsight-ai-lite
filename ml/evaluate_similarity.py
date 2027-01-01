"""Evidence for the duplicate threshold. Run: python -m ml.evaluate_similarity"""
import csv
from pathlib import Path
from app.ai import similarity_scores

folder = Path(__file__).parent
with open(folder / "duplicate_pairs.csv", encoding="utf-8") as f:
    pairs = list(csv.DictReader(f))
scored = [(similarity_scores(p["text_a"], [p["text_b"]])[0], p["duplicate"] == "1")
          for p in pairs]
lines = [f"Pairs: {len(pairs)}", "threshold precision recall F1"]
for threshold in [0.10, 0.15, 0.20, 0.25, 0.30, 0.40]:
    tp = sum(s >= threshold and d for s, d in scored)
    flagged = sum(s >= threshold for s, _ in scored)
    total = sum(d for _, d in scored)
    precision = tp / flagged if flagged else 0
    recall = tp / total
    f1 = 2 * precision * recall / (precision + recall) if tp else 0
    lines.append(f"{threshold:.2f}      {precision:.3f}     {recall:.3f}  {f1:.3f}")
report = "\n".join(lines)
print(report)
(folder / "similarity_results.txt").write_text(report + "\n", encoding="utf-8")
