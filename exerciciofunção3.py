def soma_imposto():
    taxa = float(input("Digite a porcentagem do imposto(Não é necessário digitar o simbolo de %):\n"))
    custo = float(input("Digite o valor do produto: \n"))
    imposto = custo * (taxa / 100)
    preco_final = custo + imposto
    return preco_final


resultado = soma_imposto()

print("O preço final com imposto é: R$", resultado)
