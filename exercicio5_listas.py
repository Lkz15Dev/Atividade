import random

nomes = []

while True:
    nome = input("Digite o nome de quem comprou a rifa: ")

    if not nome:
        break

    nomes.append(nome)

if len(nomes) > 0:
    ganhador = random.choice(nomes)

    print("O ganhador da rifa foi:", ganhador)
else:
    print("Nenhum participante foi cadastrado.")
