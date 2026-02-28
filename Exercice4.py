a = float(input("Entrez le premier nombre : "))
b = float(input("Entrez le deuxième nombre : "))

print("1: Addition  2: Soustraction  3: Multiplication  4: Division")
op = input("Choisissez une opération : ")

if op == "1":
    print("Résultat :", a + b)
elif op == "2":
    print("Résultat :", a - b)
elif op == "3":
    print("Résultat :", a * b)
elif op == "4":
    if b == 0:
        print("Erreur : division par zéro impossible.")
    else:
        print("Résultat :", a / b)
else:
    print("Opération invalide.")