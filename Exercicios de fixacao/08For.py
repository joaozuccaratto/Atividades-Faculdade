numero = int(input("\nDigite um número inteiro para ver sua tabuada: "))

print(f"Tabuada do {numero}:")
print("-" * 30)

# Laço for com range() para exibir tabuada de 1 a 10
for i in range(1, 11):
    resultado = numero * i
    print(f"{numero} x {i:2d} = {resultado:3d}")

print("-" * 30)
