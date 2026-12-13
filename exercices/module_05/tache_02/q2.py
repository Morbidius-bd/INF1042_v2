try:
  note_1 = float(input("Entrez une note sur 100"))
  note_2 = float(input("Entrez une note sur 100"))

  if (note_1 < 0 or note_1 > 100) or (note_2 < 0 or note_2 > 100):
    raise ValueError("Erreur : la note doit être entre 0 et 100.")

except ValueError as erreur:
  print(Erreur)
else:
  moyenne = (note_1 + note_2) / 2
  print(f"Moyenne : {moyenne:.2f}")

finally:
  print("Fin du programme")
