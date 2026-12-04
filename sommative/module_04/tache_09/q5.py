eleves = [
    {
        "nom": "Ava",
        "niveau": 12,
        "activites": ["programmation", "robotique", "mathématiques"]
    },
    {
        "nom": "Léo",
        "niveau": 10,
        "activites": ["échecs", "débat"]
    },
    {
        "nom": "Chloé",
        "niveau": 11,
        "activites": ["théâtre", "musique", "arts plastiques", "photographie"]
    },
    {
        "nom": "Noah",
        "niveau": 9,
        "activites": ["basket-ball"]
    }
]


for eleve in eleves:
  print(f"-{eleve['nom']}")

for eleve in eleves:
  if eleve["niveau"] == 12:
    print(f"-{eleve['nom']}")

for eleve in eleves:
  print(f"-{eleve['activites']}")

eleve_max_activites = eleves[0]
for eleve in eleves:
  if len(eleve["activites"]) > len(eleve_max_activites["activites"]):
    eleve_max_activites = eleve

print(eleve_max_activites["nom"], "a le plus d'activités avec", len(eleve_max_activites["activites"]))

for eleve in eleves:
  if "robotique" in eleve["activites"]:
    print(f"-{eleve['nom']}")