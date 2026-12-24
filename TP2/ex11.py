j = {0:"dimanche",1:"lundi",2:"mardi",3:"mercredi",4:"jeudi",5:"vendredi",6:"samedi"}
a = int(input("donner un numéro entre 0 et 6: "))
if a in j:
    print(j[a])
else:
    print("ENTRE 0 ET 6!")