# TP5 - Exercice 3 : Analyse d'un texte
phrase = input("Saisissez une phrase du domaine biomédical : ")

print("Majuscules :", phrase.upper())
print("Minuscules :", phrase.lower())
print("Nombre de caractères :", len(phrase))

mots = phrase.split()
print("Nombre de mots :", len(mots))

voyelles = "aeiouyàâäéèêëîïôöùûü"
nombre = 0
for lettre in phrase.lower():
    if lettre in voyelles:
        nombre += 1
print("Nombre de voyelles :", nombre)

print("Mots :")
for mot in mots:
    print(mot)

if mots:
    plus_long = max((m.strip(".,;:!?") for m in mots), key=len)
    print("Mot le plus long :", plus_long)
else:
    print("Aucun mot saisi.")
