import pandas as pd
import sqlite3
from sklearn.metrics import cohen_kappa_score

df = pd.read_csv("data/labels.csv")
same = (df["annotator_a"] == df["annotator_b"]).sum()
agreement = same / len(df) * 100
kappa = cohen_kappa_score(df["annotator_a"], df["annotator_b"])

print(f"Rows reviewed: {len(df)}")
print(f"Exact agreement: {agreement:.1f}%")
print(f"Cohen's kappa: {kappa:.3f}")

disagreements = df[df["annotator_a"] != df["annotator_b"]]
print("\nItems that need a second look:")
print(disagreements.to_string(index=False))

con = sqlite3.connect("annotation.db")
df.to_sql("labels", con, if_exists="replace", index=False)
con.close()
