peso = float(input("Digite seu peso: "))
altura = float (input("digite sua altura: "))

calculo = peso / altura ** 2

if calculo < 18.5:
    print("abaixo do peso")
    
elif calculo >= 18.5 and calculo < 25:
    print("peso ideal")

else: print("acima do peso")