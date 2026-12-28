val1 = input("Nombre 1 ? ")

if(val1.isnumeric() == False) : 
    raise SystemExit("Wrong input 1")

val2 = input("Nombre 2 ? ")
if(val2.isnumeric() == False) :
    raise SystemExit("Wrong input 2")

nombre1 = int(val1)
nombre2 = int(val2)

op = input("Quelle operation")

if(op == "*") : 
    print("Le résultat est égal à ")
elif(op == "-") : 
    print("Le résultat est égal à ")
elif(op == "+") : 
    print("Le résultat est égal à ")
elif(nombre2 == 0 and op == "/") : 
    raise SystemExit("Impossible to divide by 0")
elif(op == "/") : 
    print("Le résultat est égal à ")
else :
    raise SystemExit("Wrong operation")



if(op == "*") : 
    result = nombre1 * nombre2
elif(op == "-") : 
    result = nombre1 - nombre2
elif(op == "+") : 
    result = nombre1 + nombre2
elif(op == "/") : 
    result =round(nombre1 / nombre2)

print(result)

