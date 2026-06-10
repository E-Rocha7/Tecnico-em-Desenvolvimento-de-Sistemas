nomes = []

for i in range (6):
    nome = input ("digite um nome: ")
    nomes.append (nome)

nome_delet = input ("digite um nome para ser removido da lista")
for nome in  nomes:
    if(nome == nome_delet):
        nomes.remove(nome)

print (nomes)
