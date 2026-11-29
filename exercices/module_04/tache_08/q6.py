import pandas as pd

df = pd.read_csv("basket.csv", encoding="utf-8")

counts_by_team_country = (
    df.groupby(["Team", "country"], as_index=False)
      .size()
      .rename(columns={"size": "nb_joueurs"})
)

print(counts_by_team_country.to_string(index=False))
