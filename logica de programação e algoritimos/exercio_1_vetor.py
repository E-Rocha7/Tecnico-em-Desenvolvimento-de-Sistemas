numeros = []
cont_pares = 0

for i in range(10):
    num = int(input("digite um numero: "))
    numeros.append(num)
 
for numeros in numeros:
    if(numeros %2 == 0):
        cont_pares = cont_pares+1

print("A quantidade de pares é: ", cont_pares)