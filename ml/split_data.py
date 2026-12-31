from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split

SEED = 42
folder = Path(__file__).parent
df = pd.read_csv(folder / "issues.csv")

print("Missing text:", df["text"].isna().sum())
print("Exact duplicates:", df["text"].dropna().duplicated().sum())
df = df.dropna(subset=["text"])

# split report groups, not single rows
groups = df[["group_id", "label"]].drop_duplicates()
train_g, rest = train_test_split(
    groups, train_size=28, stratify=groups["label"], random_state=SEED)
dev_g, test_g = train_test_split(
    rest, train_size=8, stratify=rest["label"], random_state=SEED)

for name, part in [("train", train_g), ("dev", dev_g), ("test", test_g)]:
    out = df[df["group_id"].isin(part["group_id"])]
    out.to_csv(folder / f"{name}.csv", index=False)
    print(name, len(out))