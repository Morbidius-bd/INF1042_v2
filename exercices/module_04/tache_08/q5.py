import pandas as pd

df = pd.read_csv("basket.csv", encoding="utf-8")

# S'assurer que la colonne salary est numérique
df["salary"] = pd.to_numeric(df["salary"], errors="coerce")

stats_by_position = df.groupby("position", as_index=False)["salary"].agg(
    moyenne="mean",
    max="max",
    min="min"
)

print(stats_by_position.to_string(index=False))
