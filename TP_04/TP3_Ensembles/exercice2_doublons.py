# TP3 - Exercice 2 : Détection des identifiants en double
ID = ["EQ001", "EQ002", "EQ003", "EQ002", "EQ004", "EQ001", "EQ005", "EQ003"]

uniques = set(ID)
print("Identifiants uniques :", sorted(uniques))
print("Nombre d'identifiants uniques :", len(uniques))
print("Éléments dans la liste :", len(ID), "| dans l'ensemble :", len(uniques))

print("Identifiants apparaissant plusieurs fois :")
for i in sorted(uniques):
    if ID.count(i) > 1:
        print(i, ":", ID.count(i), "fois")
