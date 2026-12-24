spo2 = [98, 97, 95, 99, 94, 96, 98]

print(spo2[0], spo2[-1])          # 1
spo2.append(97)                    # 2
spo2[4] = 95                       # 3
print(spo2.count(98))              # 4
alertes = [v for v in spo2 if v < 96]  # 5
moyenne = sum(spo2) / len(spo2)    # 6
print(alertes, moyenne)