dados_originais = [10, 20, 30]

dados_referencia = dados_originais

dados_copia = [10, 20, 30]

print(f"dados_originais: {dados_originais}")
print(f"dados_referencia: {dados_referencia}")
print(f"dados_referencia is dados_originais: {dados_referencia is dados_originais}")
print(f"ID de dados_originais: {id(dados_originais)}")
print(f"ID de dados_referencia: {id(dados_referencia)}")

print(40 * "_")

print(f"dados_originais: {dados_originais}")
print(f"dados_copia: {dados_copia}")
print(f"dados_copia is dados_originais: {dados_copia is dados_originais}")
print(f"ID de dados_originais: {id(dados_originais)}")
print(f"ID de dados_copia: {id(dados_copia)}")
