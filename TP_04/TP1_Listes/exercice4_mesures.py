# TP1 - Exercice 4 : Analyse de plusieurs mesures
patient_A = [36.8, 37.2, 37.0, 36.9]
patient_B = [37.1, 38.0, 37.5, 37.3]

mesures = patient_A + patient_B
print("Listes fusionnées :", mesures)
print("Moyenne :", round(sum(mesures) / len(mesures), 2))
print("Maximum :", max(mesures))
print("Minimum :", min(mesures))
print("Supérieures à 37.5 :", [m for m in mesures if m > 37.5])

triees = sorted(mesures)
print("Liste triée :", triees)
