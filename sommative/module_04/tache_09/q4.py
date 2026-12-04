inventaire = {
    "stylos": 24,
    "cahiers": 15,
    "gommes": 10
}

print(inventaire["cahiers"])

inventaire["marqueurs"] = 18

inventaire["stylos"] = 30

del inventaire["gommes"]

for produit, quantité in inventaire.items():
  print(produit; quantité)

for quantité in inventaire:
  print(sum(quantité))

