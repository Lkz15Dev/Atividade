def calculo_area_circulo():
    raio=int(input("digite o valor do raio do circulo:\n"))
    pi=3.14
    areaC=raio*raio*pi
    return print(f"A área do seu Circulo é: {areaC}")

def calculo_area_triangulo():
    base=int(input("Digite a base do Triângulo:\n"))
    altura=int(input("Digite a altura do Triângulo:\n"))
    areaT=base*altura/2
    return print(f"A área do seu Triângulo é: {areaT}")

def calculo_area_retangulo():
    baseR=int(input("Digite a base do Retângulo:\n"))
    alturaR=int(input("Digite a altura do Retângulo:\n"))
    areaR=baseR*alturaR
    return print(f"A área do seu Retângulo é: {areaR}")

while True:
    print("*"*45)
    print("Cálculo das áreas de figuras geométricas")
    print("1.Circulo")
    print("2.Triângulo")
    print("3.Retângulo")
    print("*"*45)
    area=int(input("Qual figura deseja calcular a Área?\n"))
    
    
    if area == 1:
        calculo_area_circulo()
        
    elif area == 2:
        calculo_area_triangulo()

    elif area == 3:
        calculo_area_retangulo()

    continuar=input("Digite S ou N para continuar\n").upper()
    if continuar == "S":
         continue
    elif continuar == "N":
         break
    print("Valor calculado. Obrigado por nos escolher")