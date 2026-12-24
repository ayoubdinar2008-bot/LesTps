# TP4 - Exercice 2 : Gestion des équipements biomédicaux
equipements = {"ECG001": "Fonctionnel", "IRM001": "En maintenance",
               "SCN001": "Fonctionnel", "ECH001": "Hors service"}

print("Équipements :", equipements)
print("État de IRM001 :", equipements["IRM001"])

equipements["DEF001"] = "Fonctionnel"
equipements["ECH001"] = "En maintenance"
del equipements["SCN001"]

print("Équipements fonctionnels :")
compteur = 0
for code, etat in equipements.items():
    if etat == "Fonctionnel":
        print(code)
        compteur += 1

print("Nombre total :", len(equipements))
print("Nombre de fonctionnels :", compteur)
