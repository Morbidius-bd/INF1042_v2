texte = input("Insérer votre age:")

try:
age = int(texte)

except ValueError:
print("Erreur : l'âge doit être un nombre entier")

else:
print("Vous avez {age} ans")
