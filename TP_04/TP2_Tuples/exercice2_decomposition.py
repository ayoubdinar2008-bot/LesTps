# TP2 - Exercice 2 : Décomposition des données
resultat = ("ECG001", "Patient A", 78, "Normal")

identifiant, patient, frequence, etat = resultat
print("Identifiant :", identifiant)
print("Patient :", patient)
print("Fréquence :", frequence)
print("Résultat :", etat)

# Échange de deux variables
identifiant, patient = patient, identifiant
print("Après échange :", identifiant, "|", patient)
# On les remet dans le bon ordre
identifiant, patient = patient, identifiant

nouveau = (identifiant, frequence, etat)
print("Nouveau tuple :", nouveau)

date_mesure = ("24/12/2026",)  # la virgule est obligatoire
final = nouveau + date_mesure
print("Tuple concaténé :", final)
