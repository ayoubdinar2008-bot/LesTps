matin = [12.0, 12.5, 13.1, 11.8]
soir = [13.4, 14.0, 12.9, 13.2]

toutes_mesures = matin + soir

print("Max:", max(toutes_mesures))
print("Min:", min(toutes_mesures))

triee = sorted(toutes_mesures)
print("Triee:", triee)

somme_ecarts = 0
for i in range(len(matin)):
    somme_ecarts += soir[i] - matin[i]

moyenne_ecart = somme_ecarts / len(matin)
print("Moyenne ecart:", moyenne_ecart)