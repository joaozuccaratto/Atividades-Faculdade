caracteres_proibidos = "*#@"
nome_auditor = input("Digite o nome do auditor: ")

while "*" in nome_auditor or "#" in nome_auditor or "@" in nome_auditor:
    print(f"Erro! O nome contém caracteres proibidos (* ou # ou @)")
    nome_auditor = input("Digite o nome do auditor novamente: ")

print(f"Nome do auditor válido: {nome_auditor}")