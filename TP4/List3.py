equip = ["ECG", "IRM", "Scanner", "Echographe", "Moniteur multiparametrique"]

equip_copy = equip.copy()
equip_copy.remove("Scanner")

print("IRM existe:", "IRM" in equip)

filtres = []
for e in equip:
    if len(e) >= 8:
        filtres.append(e.lower())

print("Originale:", equip)
print("Copie:", equip_copy)
print("Filtres:", filtres)