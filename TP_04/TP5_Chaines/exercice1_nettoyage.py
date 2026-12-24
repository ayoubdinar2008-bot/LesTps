# TP5 - Exercice 1 : Nettoyage des données
identifiant = " p001-2026 "

print("Chaîne initiale :", repr(identifiant))
resultat = identifiant.strip()
print("Sans espaces :", resultat)
resultat = resultat.upper()
print("En majuscules :", resultat)
resultat = resultat.replace("-", "_")
print("Tiret remplacé :", resultat)
print("Commence par P001 :", resultat.startswith("P001"))
print("Contient 2026 :", "2026" in resultat)
print("Résultat final :", resultat)
