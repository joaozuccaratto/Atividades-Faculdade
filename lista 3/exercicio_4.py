saldo = 1000.0

checkpoint = saldo

print(f"Saldo inicial: R$ {saldo:.2f}")

for i in range(1, 5):
    valor = float(input(f"Transação {i}: Digite o valor (positivo para crédito, negativo para débito): R$ "))
    
    if valor < 0 and saldo + valor < 0:
        print(f"  ✗ ERRO: Saldo insuficiente! Débito de R$ {valor:.2f} não pode ser realizado.")
        print(f"  Saldo disponível: R$ {saldo:.2f}")
    else:
        saldo += valor
        
        if (valor) > 500.0:
            print(f"ALERTA: Transação de alto valor! R$ {valor:.2f}")
        
        if valor > 0:
            print(f"  ✓ Crédito de R$ {valor:.2f}")
        else:
            print(f"  ✗ Débito de R$ {valor:.2f}")
        
        print(f"  Saldo atual: R$ {saldo:.2f}")

print(f"Saldo final após 4 transações: R$ {saldo:.2f}")

print(f"checkpoint é igual ao saldo? {checkpoint == saldo}")
print(f"id(saldo): {id(saldo)}")
print(f"id(checkpoint): {id(checkpoint)}")