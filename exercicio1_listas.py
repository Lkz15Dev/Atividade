numeros = []

quantidade = int(input("Quantos números inteiros deseja colocar? "))

for i in range(quantidade):
	numero = int(input(f"Digite o {i + 1}º número inteiro: "))
	numeros.append(numero)

pares = 0
impares = 0

for numero in numeros:
	if numero % 2 == 0:
		pares += 1
	else:
		impares += 1

print("Números indicados:", numeros)
print("Quantidade de pares:", pares)
print("Quantidade de ímpares:", impares)
