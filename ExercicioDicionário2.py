dicionario_principal = {}
dicionario_backup = {}

while True:
    chave = input("Digite a chave (pressione Enter para encerrar): ").strip()
    if not chave:
        break

    dado = input("Digite o dado: ")
    dicionario_principal[chave] = dado
    dicionario_backup[chave] = dado

    if len(dicionario_principal) == 5:
        print("Dados do dicionário principal:")
        for chave, dado in dicionario_principal.items():
            print(f"{chave}: {dado}")
        dicionario_principal.clear()

    if len(dicionario_principal) > 5:
        print("O dicionário principal atingiu o limite de 5 elementos. Os dados foram transferidos para o dicionário de backup.")
        dicionario_principal.clear()
        print(f"Dados do dicionário de backup:{dicionario_backup}")