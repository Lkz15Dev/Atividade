numeros = []

def maior_numero():
    while True:
        numero = int(input("Digite um número: \n"))
        numeros.append(numero)

        continuar = input("Deseja continuar? (S/N): ").strip().upper()
        if continuar == "N":
            break
        elif continuar == "S":
            continue
        print("Opção inválida.")

    if not numeros:
        print("Nenhum número foi informado.")
        return None

    maior = max(numeros)
    print("O maior número é:", maior)
    return maior

maior_numero()