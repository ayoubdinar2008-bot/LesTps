patient_A = [36.8, 37.2, 37.0, 36.9]
patient_B = [37.1, 38.0, 37.5, 37.3]

# 1. Fusionner les deux listes
mesures = patient_A + patient_B
print("Fusion:", mesures)

# 2. Calculer la moyenne
moyenne = sum(mesures) / len(mesures)
print("Moyenne:", moyenne)

# 3. Trouver la valeur maximale
print("Max:", max(mesures))

# 4. Trouver la valeur minimale
print("Min:", min(mesures))

# 5. Afficher les mesures superieures a 37.5
for m in mesures:
    if m > 37.5:
        print(m)

# 6. Nouvelle liste triee par ordre croissant
mesures_triees = sorted(mesures)
print("Liste triee:", mesures_triees)