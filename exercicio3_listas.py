palavras = []

while True:
	palavra = input("Digite uma palavra (ou pressione Enter): ").strip()
	if not palavra:
		break
	palavras.append(palavra)

if palavras:
	maior = max(palavras, key=len)
	print(f'A palavra com mais caracteres é "{maior}", com {len(maior)} caracteres.')
else:
	print("Nenhuma palavra foi digitada.")
