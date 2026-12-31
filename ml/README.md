# Week 05: Issue-Category Classifier

Student: Donia (GitHub: DoniaShwaiat)

## Run (from the project root)
```
python -m pip install -r ml/requirements.txt
python ml/prepare_data.py
python ml/split_data.py
python ml/train.py
python ml/evaluate.py
```

## Method
- Data, source, license and label rules: DATA.md
- Split by report group (seed 42): train 56, dev 16, test 24
- TF-IDF (1-2 grams) + Logistic Regression, C chosen on dev
- Baseline: majority class

## Results (test, 24 samples)
Model: accuracy 0.417, macro precision 0.396, recall 0.417, F1 0.397.
Full per-class report for both: evaluation.txt

| Class (6 each) | Correct |
|---|---|
| feature | 6 |
| documentation | 2 |
| performance | 2 |
| bug | 0 |

## Error analysis
- Bugs were predicted as documentation (4) or performance (2).
- Performance reports were predicted as bug (4).
- "Please document..." was predicted as feature, likely because of "Please".
- TF-IDF relies on shared words and does not understand meaning.

## Limitations
- Small, fictional, English-only dataset.
- Each report has a near-copy, so the 24 test rows are only 12 distinct reports.
- Not reliable enough for real use. More varied data is needed.