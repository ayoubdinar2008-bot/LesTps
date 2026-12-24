# TP3 - Exercice 3 : Comparaison des compétences techniques
groupe_A = {"Python", "C", "SQL", "Git"}
groupe_B = {"Python", "Java", "SQL", "Linux"}

print("Communes :", groupe_A & groupe_B)
print("Propres au groupe A :", groupe_A - groupe_B)
print("Propres au groupe B :", groupe_B - groupe_A)
print("Toutes les compétences :", groupe_A | groupe_B)

if groupe_A.issuperset(groupe_B):
    print("Le groupe A possède toutes les compétences du groupe B.")
else:
    print("Le groupe A ne possède pas toutes les compétences du groupe B.")
