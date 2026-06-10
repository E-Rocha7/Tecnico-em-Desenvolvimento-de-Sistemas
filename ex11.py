# Leitura dos dados do produto
nome = input("Digite o nome do produto: ")
preco = float(input("Digite o preço do produto: R$ "))
opcao = int(input(
    "Escolha a garantia:\n"
    "1 - Sem garantia\n"
    "2 - Garantia de 1 ano\n"
    "3 - Garantia de 2 anos\n"
    "Opção: "
))

# Calculando o valor da garantia
match opcao:
    case 1:
        garantia = "Sem garantia"
        valor_final = preco
    case 2:
        garantia = "Garantia de 1 ano"
        valor_final = preco + (preco * 0.10)
    case 3:
        garantia = "Garantia de 2 anos"
        valor_final = preco + (preco * 0.20)
    case _:
        garantia = "Opção inválida"
        valor_final = preco

# Criando o dicionário do produto
produto = {
    "nome": nome,
    "preco_original": preco,
    "garantia": garantia,
    "valor_final": valor_final
}

# Exibindo o resumo
print("\nResumo da Compra")
print(f"Produto: {produto['nome']}")
print(f"Preço original: R$ {produto['preco_original']:.2f}")
print(f"Garantia escolhida: {produto['garantia']}")
print(f"Valor final: R$ {produto['valor_final']:.2f}")