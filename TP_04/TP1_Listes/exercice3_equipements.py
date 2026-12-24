# TP1 - Exercice 3 : Gestion des équipements biomédicaux
equip = ["ECG", "IRM", "Scanner", "Échographe", "Moniteur multiparamétrique"]

print("Équipements :", equip)

equip.append("Défibrillateur")
equip.remove("Scanner")

if "ECG" in equip:
    print("ECG existe dans la liste.")
else:
    print("ECG n'existe pas dans la liste.")

print("Noms de plus de 8 caractères :")
for e in equip:
    if len(e) > 8:
        print(e)

print("Nombre total d'équipements :", len(equip))

copie = equip.copy()
print("Liste originale :", equip)
print("Copie :", copie)
