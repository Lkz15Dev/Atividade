produto = {'id':101, 'nome': 'Notebook Gamer', 'preco': 5500.00, 'estoque':5}
print(f"O produto {produto['nome']} custa R$ {produto['preco']:.2f}")
print(produto.get('nome'))
print(produto.get('cor'))
print(produto.get('fabricante'))
produto['cor'] = input("Digite a cor do produto: ")
produto['fabricante'] = input("Digite o fabricante do produto: ")

if 'cor' == "preto":
    produto.update({'cor': 'azul'})
print(f"O produto {produto['nome']} custa R$ {produto['preco']:.2f} e está disponível na cor {produto['cor']} e fabricado por {produto['fabricante']}.")