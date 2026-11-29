import pandas as pd

df = pd.read_csv("basket.csv", encoding="utf-8")
df["salary"] = pd.to_numeric(df["salary"], errors="coerce")

top_teams = df[["Team", "salary"]].nlargest(10, "salary")

print(top_teams.to_string(index=False))
