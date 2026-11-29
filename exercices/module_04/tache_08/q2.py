import pandas as pd

df = pd.read_csv("basket.csv", encoding="utf-8")

positions = ["PG", "SG", "SF", "PF", "C"]
counts = df["Position"].value_counts().reindex(positions, fill_value=0)

print(counts)
