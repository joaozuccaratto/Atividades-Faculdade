nome = input("Digite o seu nome: ")
renda = float(input("Digite a sua Renda: "))
gasto_mensal = float(input("Digite seu gasto mensal: "))
coragem = int(input("Digite seu nivel de coragem: (1/10) "))

sobra = renda - gasto_mensal
reserva_ideal = gasto_mensal * 6
falta = reserva_ideal - sobra
anos = 0

if gasto_mensal > renda:
    print("Emergencia financeira")

else: 
    print("falta isso para sua reserva de segurança: ", reserva_ideal - sobra)

if coragem > 7:
    print("Então invista em: Açoes de Tecnologia")
elif coragem >= 4 and coragem <= 7:
        print("Então invista em: Fundos imobiliarios")
else:
    print("Então invista em: Tesouro Direto")

while anos <= 0:
    anos = int(input("Quantos anos pretende investir? "))