saldo = 500

while True:
    print("1. Depositar")
    print("2. Sacar")
    print("3. Sair")
    
    opcao = int(input("Escolha uma opção: "))
    
    if opcao == 1:
        valor_deposito = float(input("Digite o valor a ser depositado: "))
        saldo += valor_deposito
        print(f"Depósito realizado. Saldo atual: R${saldo:.2f}")
        
    elif opcao == 2:
        valor_saque = float(input("Digite o valor a ser sacado: "))
        if valor_saque <= saldo:
            saldo -= valor_saque
            print(f"Saque realizado. Saldo atual: R${saldo:.2f}")
        else:
            print("Saldo insuficiente para realizar o saque.")
            
    elif opcao == 3:
        print("Saindo do programa.")
        break