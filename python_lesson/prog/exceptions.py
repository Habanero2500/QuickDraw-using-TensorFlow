

try :
    numerator = int(input("Numérateur : "))
    denominateur = int(input("Dénominateur : "))    
    print("Le résultat est : ", numerator / denominateur)
except ZeroDivisionError : 
    print("Diviser par zéro est interdit")
except ValueError : 
    print("Conversion incorrecte")