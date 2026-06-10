# Lista para armazenar os medicamentos
medicamentos = []

# Cadastro de 4 medicamentos
for i in range(4):
    print(f"\nCadastro do medicamento {i + 1}")

    nome = input("Nome do medicamento: ")
    fabricante = input("Fabricante: ")
    quantidade = int(input("Quantidade em estoque: "))
    preco = float(input("Preço: R$ "))

    # Criando o dicionário do medicamento
    medicamento = {
        "nome": nome,
        "fabricante": fabricante,
        "quantidade": quantidade,
        "preco": preco
    }

    # Adicionando na lista
    medicamentos.append(medicamento)

# Exibindo medicamentos com quantidade menor que 10
print("\nMedicamentos com quantidade menor que 10:")

for med in medicamentos:
    if med["quantidade"] < 10:
        print(f"""
Nome: {med['nome']}
Fabricante: {med['fabricante']}
Quantidade: {med['quantidade']}
Preço: R$ {med['preco']:.2f}
""")