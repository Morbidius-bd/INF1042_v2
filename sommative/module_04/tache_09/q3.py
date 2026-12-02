liste_a = ["Batterie", "Basse", "Piano", "Basse", "Guitare", "Batterie"]
liste_b = ["Piano", "Voix", "Guitare", "Synthé", "Piano"]

set_a = set(liste_a)
set_b = set(liste_b)

print(set_a)
print(set_b)

print(set_a.intersection(set_b))

instruments_uniques = set_a ^ set_b
print(instruments_uniques)

print(set_a.union(set_b))

