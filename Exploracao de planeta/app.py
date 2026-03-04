print("Aterrissagem concluida, VAMOS EXPLORAR!")
print("...........")

dados = None

obstaculo = input("Encontrou um obstáculo físico? (sim/nao) ")
if obstaculo == "sim":
    print("encontraram obstáculo (montanha) ")
    escolha = input("Decidem escalar ou contornar? (escalar/contornar) ")
    if escolha == "escalar":
        print("A equipe optou por escalar a montanha.")
    elif escolha == "contornar":
        print("A equipe optou por contornar a montanha.")
else:
    print("Nenhum obstáculo físico no caminho. Continuando a exploração.")

exploracao = input("encontraram alguma área rica em minerais ou com sinais de vida? (sim/nao)")
if exploracao == "sim":
    tipo_descoberta = input("Qual? (area rica/sinais de vida) ")
    if tipo_descoberta == "area rica":
        dados = input("Quais são seus dados cientificos coletados? ")
        print(f"Dados coletados: {dados}")
    elif tipo_descoberta == "sinais de vida":
        dados = input("Quais são seus dados cientificos coletados? ")
        print(f"Dados coletados: {dados}")
else:
    print("Nada encontrado.")

decisao = input("Continuar a exploração ou retornar a nave? (continuar/retornar) ")
if decisao == "continuar":
    print("Vamos continuar explorando")
else:
    if dados:
        print(f"Fim da exploração, retornando para terra com nossas descobertas: {dados}")
    else:
        print("Fim da exploração, retornando para terra sem dados coletados.")