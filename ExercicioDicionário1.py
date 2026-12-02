agenda = {}

while True:
    cpf = input("Digite o CPF (pressione Enter para encerrar): ").strip()
    if not cpf:
        break

    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))
    telefone = input("Digite o telefone: ")
    agenda[cpf] = {
        "nome": nome,
        "idade": idade,
        "telefone": telefone,
    }

for cpf, dados in agenda.items():
    print(f"CPF: {cpf} | Nome: {dados['nome']} | Idade: {dados['idade']} | Telefone: {dados['telefone']}")