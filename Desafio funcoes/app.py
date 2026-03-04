def limpar_vendas(lista_vendas):
    vendas_limpas = []
    for venda in lista_vendas:
        if venda > 0 and venda < 10000:
            vendas_limpas.append(venda)
    return vendas_limpas


def analisar_dados(lista_limpa):
    total = sum(lista_limpa)
    
    if len(lista_limpa) > 0:
        media = total / len(lista_limpa)
    else:
        media = 0
    
    return (total, media) 


def definir_status(media):
    if media > 5000:
        return "Alta Performance"
    elif 2000 <= media <= 5000:
        return "Performance Estável"
    else:
        return "Performance Crítica"


filial = input("Digite o nome da filial: ")

vendas = []

while True:
    valor = float(input("Digite o valor da venda (0 para encerrar): "))
    
    if valor == 0:
        break
    
    vendas.append(valor)


vendas_limpas = limpar_vendas(vendas)
total, media = analisar_dados(vendas_limpas)
status = definir_status(media)


print(f"Filial: {filial}")
print(f"Status: {status}")
print(f"Faturamento Total: R$ {total:.2f}")
print(f"Média de Vendas: R$ {media:.2f}")

print("\nVendas Válidas:")
for i, venda in enumerate(vendas_limpas, start=1):
    print(f"{i}. R$ {venda:.2f}")