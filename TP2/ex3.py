
X = int(input("donner le nombre: "))
if X < 0:
    X=-X
elif X > 0:
    print("le nombre est positif")
else:
    print("le nombre est nul")
print("la valeur absolue de X est:", X)