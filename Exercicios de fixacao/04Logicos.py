print("APROVAÇÃO - Frequência e Nota")

nota1 = 7.5
nota2 = 6.5
media = (nota1 + nota2) / 2
aulas_totais = 100
aulas_presentes = 75
frequencia = (aulas_presentes / aulas_totais) * 100

# Aprovado se FREQUÊNCIA >= 75% E NOTA >= 7.0
if frequencia >= 75 and media >= 7.0:
    print(f"✓ Aprovado! Frequência: {frequencia:.1f}% | Média: {media:.1f}")
else:
    print(f"✗ Reprovado! Frequência: {frequencia:.1f}% | Média: {media:.1f}")

