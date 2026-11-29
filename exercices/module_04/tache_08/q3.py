import pandas as pd

df = pd.read_csv("basket.csv", encoding="utf-8")

# S'assurer que la colonne ppg est bien numérique
df["ppg"] = pd.to_numeric(df["ppg"], errors="coerce")

# Filtrer les joueurs avec ppg < 5
low_scorers = df[df["ppg"] < 5]

# Exporter vers low_scorers.csv sans l'index pandas
low_scorers.to_csv("low_scorers.csv", index=False, encoding="utf-8")

print(f"{len(low_scorers)} joueur(s) exporté(s) vers low_scorers.csv")
