patient = ("P001", "Ahmed", 25, 1.75, 70.5)

# 1. Afficher le tuple complet
print(patient)

# 2. Afficher l'identifiant
print("ID:", patient[0])

# 3. Afficher le nom
print("Nom:", patient[1])

# 4. Afficher son age
print("Age:", patient[2])

# 5. Afficher sa taille et son poids
print("Taille:", patient[3], "Poids:", patient[4])

# 6. Afficher le nombre d'elements
print("Nombre d'elements:", len(patient))

# 7. Verifier si "Ahmed" existe dans le tuple
print("Ahmed existe:", "Ahmed" in patient)

# 8. Essayer de modifier l'age
# patient[2] = 26  --> Erreur (TypeError): les tuples sont immuables (on ne peut pas les modifier)