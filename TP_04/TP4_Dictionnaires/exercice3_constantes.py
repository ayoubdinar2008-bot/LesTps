# TP4 - Exercice 3 : Suivi des constantes vitales
constantes = {"temperature": 37.2, "frequence_cardiaque": 78,
              "frequence_respiratoire": 16, "saturation_oxygene": 98}

print("Constantes :", constantes)
print("Température :", constantes["temperature"])

constantes["frequence_cardiaque"] = 82
constantes["pression_arterielle"] = "12/8"  # texte, donc exclue de la moyenne

for cle, valeur in constantes.items():
    print(cle, ":", valeur)

valeurs = [v for v in constantes.values() if isinstance(v, (int, float))]
print("Moyenne des valeurs numériques :", round(sum(valeurs) / len(valeurs), 2))

noms = list(constantes.keys())
print("Noms des constantes :", noms)
