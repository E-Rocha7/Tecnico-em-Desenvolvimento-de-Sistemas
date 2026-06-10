# Função para calcular o total da compra
def calcular_total(preco, quantidade):
    return preco * quantidade

# Entrada de dados
bebida = input("Digite o nome da bebida: ")
preco = float(input("Digite o preço unitário: "))
quantidade = int(input("Digite a quantidade comprada: "))

# Cálculo do total
total = calcular_total(preco, quantidade)

# Saída
print(f"Bebida: {bebida}")
print(f"Total a pagar: R$ {total:}")