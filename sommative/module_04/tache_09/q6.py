achats = [
    ("Liam", "Galaxy Battle", "PC", 59.99),
    ("Emma", "Speed Zone", "PlayStation", 49.99),
    ("Liam", "Pixel Quest", "Switch", 39.99),
    ("Noah", "Galaxy Battle", "PC", 59.99),
    ("Emma", "Sky Builder", "PC", 29.99),
    ("Olivia", "Speed Zone", "Xbox", 54.99),
    ("Liam", "Sky Builder", "PC", 29.99),
    ("Noah", "Pixel Quest", "Switch", 39.99)
]

for client, jeu, platforme, prix in achats:
  print(f"- {client} a acheté le jeu {jeu} sur {plateforme} au prix de {prix} $")

jeux_uniques = {achats[1] for achat in achats}
print(jeux_uniques)

plateformes_uniques  = {achats[2] for achat in achats}
print(plateformes_uniques)

total_depensé = sum(list(achats[3]))

achats = [
    ("Liam", "Galaxy Battle", "PC", 59.99),
    ("Emma", "Speed Zone", "PlayStation", 49.99),
    ("Liam", "Pixel Quest", "Switch", 39.99),
    ("Noah", "Galaxy Battle", "PC", 59.99),
    ("Emma", "Sky Builder", "PC", 29.99),
    ("Olivia", "Speed Zone", "Xbox", 54.99),
    ("Liam", "Sky Builder", "PC", 29.99),
    ("Noah", "Pixel Quest", "Switch", 39.99)
]


total_depense = sum(prix for client, jeu, plateforme, prix in achats)
print(f"4. Montant total dépensé : {total_depense:.2f} $")


depenses_clients = {}
for client, jeu, plateforme, prix in achats:
    depenses_clients[client] = depenses_clients.get(client, 0.0) + prix

print("\n5. Dépenses par client :")
for client, montant in depenses_clients.items():
    print(f"   - {client} : {montant:.2f} $")


meilleur_client = max(depenses_clients, key=depenses_clients.get)
print(f"\n6. Client ayant dépensé le plus : {meilleur_client} avec {depenses_clients[meilleur_client]:.2f} $")


frequence_jeux = {}
for client, jeu, plateforme, prix in achats:
    frequence_jeux[jeu] = frequence_jeux.get(jeu, 0) + 1

print("\n7. Fréquence d'achat par jeu :")
for jeu, freq in frequence_jeux.items():
    print(f"   - {jeu} : {freq} fois")


print("\n8. Achats faits sur PC :")
for client, jeu, plateforme, prix in achats:
    if plateforme == "PC":
        print(f"   - {client} a acheté {jeu} ({prix} $)")


nb_achats = len(achats)
jeux_uniques = {a[1] for a in achats}
plateformes_uniques = {a[2] for a in achats}
jeu_plus_achete = max(frequence_jeux, key=frequence_jeux.get)

print("\n--- 9. Résumé final ---")
print(f"• Nombre total d'achats : {nb_achats}")
print(f"• Jeux uniques : {', '.join(jeux_uniques)}")
print(f"• Plateformes uniques : {', '.join(plateformes_uniques)}")
print(f"• Client ayant dépensé le plus : {meilleur_client}")
print(f"• Jeu le plus acheté : {jeu_plus_achete}")
