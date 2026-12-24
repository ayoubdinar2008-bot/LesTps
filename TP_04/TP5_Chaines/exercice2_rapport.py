# TP5 - Exercice 2 : Analyse d'un compte rendu biomédical
rapport = """Patient : Ahmed
Examen : ECG
Frequence cardiaque : 78
Resultat : Normal"""

print(rapport)
print("Nombre de caractères :", len(rapport))
print("Occurrences de ECG :", rapport.count("ECG"))
print("Contient Normal :", "Normal" in rapport)

nouveau = rapport.replace("Normal", "À vérifier")
print(nouveau)

print("Lignes :", rapport.splitlines())
