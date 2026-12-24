resultat = ("ECG001", "Patient A", 78, "Normal")

# 1. Decomposer le tuple dans quatre variables
id_ecg, nom, freq, etat = resultat

# 2. Afficher chaque variable separement
print(id_ecg)
print(nom)
print(freq)
print(etat)

# 3. Echanger les valeurs de deux variables (affectation multiple)
nom, etat = etat, nom
print("Apres echange:", nom, etat)

# 4. Creer un nouveau tuple
nouveau = (id_ecg, freq, etat)
print("Nouveau tuple:", nouveau)

# 5. Concatener avec la date de mesure
date_mesure = ("24/12/2026",)
final = nouveau + date_mesure
print("Tuple final:", final)