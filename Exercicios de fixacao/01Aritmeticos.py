num1 = int(input("Digite o primeiro número inteiro: "))
num2 = int(input("Digite o segundo número inteiro: "))

# Calcula as operações
soma = num1 + num2
diferenca = num1 - num2
produto = num1 * num2
divisao_real = num1 / num2
divisao_inteira = num1 // num2
modulo = num1 % num2

# Exibe os resultados
print(f"Operações entre {num1} e {num2}:")
print(f"Soma: {num1} + {num2} = {soma}")
print(f"Diferença: {num1} - {num2} = {diferenca}")
print(f"Produto: {num1} × {num2} = {produto}")
print(f"Divisão Real: {num1} ÷ {num2} = {divisao_real:.2f}")
print(f"Divisão Inteira: {num1} // {num2} = {divisao_inteira}")
print(f"Resto (Módulo): {num1} % {num2} = {modulo}")
