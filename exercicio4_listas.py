
while True:
    L = [int(input("Digite números inteiros: "))]
    if  L== []:
        break

menor = min(L)
maior = max(L)
media_geometrica =(menor * maior)**(1/2)

print("Média geométrica entre o menor e o maior elemento:", media_geometrica)