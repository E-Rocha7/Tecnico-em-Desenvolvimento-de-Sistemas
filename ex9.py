# Leitura dos dados do pedido
sabor = input("Digite o sabor da pizza: ")
tamanho = input("Digite o tamanho da pizza (P, M ou G): ").upper()

# Definindo o preço com match/case
match tamanho:
    case "P":
        preco = 25.00
    case "M":
        preco = 35.00
    case "G":
        preco = 45.00
    case _:
        preco = 0
        print("Tamanho inválido!")

# Criando o dicionário do pedido
pedido = {
    "sabor": sabor,
    "tamanho": tamanho,
    "preco": preco
}

# Exibindo o resumo do pedido
print("\nResumo do Pedido")
print(f"Sabor: {pedido['sabor']}")
print(f"Tamanho: {pedido['tamanho']}")
print(f"Preço: R$ {pedido['preco']:.2f}")