
numeros= []
numeros_pares=[]
def num_pares():
    quant_num=int(input('Quantos números você deseja digitar? '))
    for i in range(quant_num):
        num= int(input('Digite um número: '))
        if num % 2 == 0:
            numeros_pares.append(num)
            numeros.append(num)
        else:
            numeros.append(num)
    return('Os números pares digitados foram: ',numeros_pares)
print(num_pares())