frase = "Ciência de Dados"

print(f"Frase analisada: '{frase}'")

if "D" in frase:
    print(f"   ✓ Sim, o caractere 'D' está presente na frase!")
else:
    print(f"   ✗ Não, o caractere 'D' não está na frase.")

print("\n2. Verificando se a palavra 'Python' NÃO está presente:")
if "Python" not in frase:
    print(f"   ✓ Verdadeiro! A palavra 'Python' NÃO está na frase.")
else:
    print(f"   ✗ Falso! A palavra 'Python' está na frase.")
