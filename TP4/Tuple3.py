appareil_1 = (72, 75, 78, 80)
appareil_2 = (74, 76, 79, 82)

# 1. Comparer les deux tuples
print("appareil_1 == appareil_2 :", appareil_1 == appareil_2)
print("appareil_1 < appareil_2 :", appareil_1 < appareil_2)

# 2. Creer un troisieme tuple contenant toutes les mesures
toutes = appareil_1 + appareil_2
print("Toutes les mesures:", toutes)

# 3. Afficher les mesures separement
print("Appareil 1:", appareil_1)
print("Appareil 2:", appareil_2)

# 4. Calculer la moyenne de chaque appareil
moy1 = sum(appareil_1) / len(appareil_1)
moy2 = sum(appareil_2) / len(appareil_2)
print("Moyenne 1:", moy1)
print("Moyenne 2:", moy2)

# 5. Determiner l'appareil avec la moyenne la plus elevee
if moy1 > moy2:
    print("Appareil 1 a la moyenne la plus elevee")
elif moy2 > moy1:
    print("Appareil 2 a la moyenne la plus elevee")
else:
    print("Les deux moyennes sont egales")