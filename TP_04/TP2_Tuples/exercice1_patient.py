# TP2 - Exercice 1 : Informations d'un patient
patient = ("P001", "Ahmed", 25, 1.75, 70.5)

print("Patient :", patient)
print("Identifiant :", patient[0])
print("Nom :", patient[1])
print("Âge :", patient[2])
print("Taille :", patient[3], "| Poids :", patient[4])
print("Nombre d'éléments :", len(patient))
print("Ahmed existe :", "Ahmed" in patient)

try:
    patient[2] = 26
except TypeError as erreur:
    print("Erreur :", erreur)
    print("Constat : un tuple est immuable, on ne peut pas le modifier.")
