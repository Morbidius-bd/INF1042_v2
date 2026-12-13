note_1 = int(input("Entrez une note sur 100"))
note_2 = int(input("Entres une note sur 100"))

try:
  new_note_1 = float(note_1)
  new_note_2 = float(note_2)

except ValueError:
  print("Veuillez entrer des nombres entiers.")

if note_1 and note_2 < 0 or > 100:
  raise ValueError("La note doit être un nombre entier")

else:
  moyenne = sum(note_1, note_2) / 2
  print(moyenne)

finally:
  print("Fin du programme")
