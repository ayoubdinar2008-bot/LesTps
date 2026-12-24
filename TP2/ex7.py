name1 = input('donner le nom de 1er person: ')
name2 = input('donner le nom de 2er person: ')
name3 = input('donner le nom de 3er person: ')
age1 = int(input(f"donner le age de {name1}"))
age2 = int(input(f"donner le age de {name2}"))
age3 = int(input(f"donner le age de {name3}"))

if age1>age2 and age1>age2 :
    print (f"{name1} est le plus age")
elif age2>age1 and age2>age3 :
    print (f"{name2} est le plus age")
else:
    print (f"{name3} est le plus age")

