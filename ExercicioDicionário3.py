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

print("Pessoas com 18 anos ou mais:", pessoas)
print("Pessoas menores de 18 anos:", menores_de_idade)