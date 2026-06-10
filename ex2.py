# Função para aplicar desconto de 10%
def aplicar_desconto(preco):
    return preco * 0.90

# Entrada de dados
peca = input("Digite o nome da peça: ")
preco_original = float(input("Digite o preço original: "))

# Cálculo do desconto
preco_com_desconto = aplicar_desconto(preco_original)

# Exibição dos resultados
print("Peça:", peca)
print(f"Preço original: R$ {preco_original:.2f}")
print(f"Preço com desconto: R$ {preco_com_desconto:.2f}")