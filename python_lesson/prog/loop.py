def msg(result):
    print("Le résultat est" ,result)


def aver(result, len) : 
    return result / len

nombres = input("Saisir une liste de nombres séparés par des virgules :")

liste = nombres.split(",")

liste_entiers = []

i = 0

for membres in liste : 
    liste_entiers.append(int(membres))
    i+=1
    
result = 0

for entiers in liste_entiers : 
    result+=entiers

#print("Result :", result)
msg(result)
average = aver(result, len(liste_entiers))
print("La moyenne est", average)
#print("Average :", aver)



print("Nombres supérieurs à la moyenne :")

for entiers in liste_entiers : 
    if entiers > average :
        print(entiers)




