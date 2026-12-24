# TP1 - Exercice 2 : Gestion des mesures cardiaques
frequences = [72, 75, 80, 78, 85, 90, 76, 82]

print("Fréquences :", frequences)

frequences.append(88)
print("Après ajout :", frequences)

frequences.sort()
print("Ordre croissant :", frequences)

frequences.sort(reverse=True)
print("Ordre décroissant :", frequences)

print("Nombre de mesures égales à 80 :", frequences.count(80))

if 90 in frequences:
    print("La fréquence 90 existe.")
else:
    print("La fréquence 90 n'existe pas.")

superieures = [f for f in frequences if f > 80]
print("Fréquences supérieures à 80 :", superieures)

print("Moyenne :", round(sum(frequences) / len(frequences), 2))
