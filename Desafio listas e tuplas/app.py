vendas_brutas = [
    (101, "Monitor", 5, 1200.0),
    (102, "Mouse", 50, 80.0),
    (103, "Teclado", 8, 150.0),
    (104, "Case", 3, 50.0)
]

estoque_baixo = []

for produto in vendas_brutas:
    if produto[2] < 10:
        estoque_baixo.append(produto)

print("Estoque baixo:", estoque_baixo)

valor_total = 0

for produto in vendas_brutas:
    valor_total += produto[2] * produto[3]

print("Valor total do inventário:", valor_total)

reajuste = 0.10
lista_atualizada = []

for produto in vendas_brutas:
    id_produto = produto[0]
    nome = produto[1]
    quantidade = produto[2]
    preco = produto[3]

    novo_preco = preco * (1 + reajuste)

    lista_atualizada.append((id_produto, nome, quantidade, novo_preco))

print("Lista atualizada:", lista_atualizada)