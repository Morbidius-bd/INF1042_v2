import pandas as pd

df = pd.read_csv("basket.csv", encoding="utf-8")
df["ppg"] = pd.to_numeric(df["ppg"], errors="coerce")
df["salary"] = pd.to_numeric(df["salary"], errors="coerce")

# Si vous avez une colonne "matches_joues" dans votre CSV :
if "matches_joues" in df.columns:
    df["matches_joues"] = pd.to_numeric(df["matches_joues"], errors="coerce")
    df["tot_points"] = df["ppg"] * df["matches_joues"]
    df["cout_par_point"] = df["salary"] / df["tot_points"]
    df["points_par_dollar"] = df["tot_points"] / df["salary"]
    col_tri = "cout_par_point"
else:
    # Sans colonne matches_joues : ratio salaire / ppg
    df["cout_par_ppg"] = df["salary"] / df["ppg"]
    df["points_par_dollar_1m"] = df["ppg"] / df["salary"]
    col_tri = "cout_par_ppg"

top5 = df.sort_values(col_tri, ascending=False).head(5)
print(top5[["Player", "Team", "ppg", "salary", col_tri]].to_string(index=False))
