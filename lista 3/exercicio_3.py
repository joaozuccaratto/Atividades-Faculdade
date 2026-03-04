saldo = 1000.0

print(f"Saldo inicial: R$ {saldo:.2f}")

for i in range(1, 5):
    valor = float(input(f"Transação {i}: Digite o valor (positivo para crédito, negativo para débito): R$ "))
    
    saldo += valor
    
    if valor > 0:
        print(f"  ✓ Crédito de R$ {valor:.2f}")
    else:
        print(f"  ✗ Débito de R$ {valor:.2f}")
    
    print(f"  Saldo atual: R$ {saldo:.2f}")

print(f"Saldo final após 4 transações: R$ {saldo:.2f}")
