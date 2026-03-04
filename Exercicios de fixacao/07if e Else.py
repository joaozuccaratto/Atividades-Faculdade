idade = float(input("Digite a sua idade: "))

if idade >= 18:
    print("Maior de idade.")
elif idade > 13:
    print("Juvenil")
elif idade > 5:
    print("Infantil")
else:
    print("Bebê")