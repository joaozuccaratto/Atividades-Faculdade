frase = input("Digite uma frase ou nome completo: ")

contador_vogais = 0

for caractere in frase:
    if caractere in "aeiouAEIOU":
        contador_vogais += 1

print(f'Total de vogais encontradas: {contador_vogais}')
