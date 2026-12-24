# TP1 - Exercice 1 : Gestion des températures
temperatures = [36.8, 37.1, 37.5, 38.2, 37.9, 37.4]

print("Températures :", temperatures)
print("Première :", temperatures[0], "| Dernière :", temperatures[-1])
print("Troisième heure :", temperatures[2])

temperatures.append(37.2)
print("Après ajout :", temperatures)

temperatures[1] = 37.0
print("Après modification :", temperatures)

temperatures.remove(38.2)
print("Après suppression :", temperatures)

print("Nombre de températures :", len(temperatures))
print("Moyenne :", round(sum(temperatures) / len(temperatures), 2))
print("Maximum :", max(temperatures), "| Minimum :", min(temperatures))

print("Températures supérieures à 37.5 °C :")
for t in temperatures:
    if t > 37.5:
        print(t)
