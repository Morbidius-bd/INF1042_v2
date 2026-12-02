notes = [78, 85, 92, 67, 85, 74]

print(notes)

print(notes[0])
print(notes[5])

notes.append(88)
notes.pop(1)

print(notes)

total = sum(notes)
moyenne = int(total / len(notes))
note_max = max(notes)
note_min = min(notes)

print(f"La somme des nombres de la liste est de: {total}, la moyenne: {moyenne}, la note la plus élevé est: {note_max} et la note la plus basse est: {note_min}")
