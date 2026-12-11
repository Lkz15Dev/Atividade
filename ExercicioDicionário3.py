pessoas = {}
menores_de_idade = {}

while True:
    cpf = input("Digite o CPF (pressione Enter para encerrar): ").strip()
    if not cpf:
        break

    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))
    pessoas[cpf] = {
        "nome": nome,
        "idade": idade,
    }

for cpf in list(pessoas):
    if pessoas[cpf]["idade"] < 18:
        menores_de_idade[cpf] = pessoas.pop(cpf)

for cpf, dados in pessoas.items():
    print(f"CPF: {cpf} | Nome: {dados['nome']} | Idade: {dados['idade']}")
    
for cpf, dados in menores_de_idade.items():
    print(f"CPF: {cpf} | Nome: {dados['nome']} | Idade: {dados['idade']}")
# print("Pessoas com 18 anos ou mais:", pessoas)
<<<<<<< HEAD
# print("Pessoas menores de 18 anos:", menores_de_idade)
=======
# print("Pessoas menores de 18 anos:", menores_de_idade)
>>>>>>> f7c0288 (Adicionando novas atividades)
