vetor = []
qtd_pares = 0
qtd_impares = 0

for i in range (10):
   vetor.append(input("digite um numero: "))
   
for num in vetor:
    if num %2 ==0:
        qtd_pares+=1

    else:
        qtd_impares +=1

    print("qtd pares: ", qtd pares, "\n qtd_impares: ", qtd_impares)
   