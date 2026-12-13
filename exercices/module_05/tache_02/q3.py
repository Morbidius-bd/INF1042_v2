 solde = 250.00

try:
    retrait = float(input("Entrez le montant du retrait : "))
    if retrait <= 0:
        raise ValueError("Erreur : le montant doit être positif.")
    if retrait > solde:
        raise ValueError("Erreur : fonds insuffisants.")
except ValueError as e:
    print(e)
else:
    solde -= retrait
    print(f"Nouveau solde : {solde:.2f} $")
finally:
    print("Fin de la transaction.")
