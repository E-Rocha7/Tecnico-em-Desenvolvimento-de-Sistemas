vetor = []
num_digitando = 0

for i in range(8):
    num = int(input("digite um numero: "))
    vetor.append(num)

num_digitando = int(input("digite um numero para procurar o vetor: "))

for i in range(8):
    if(vetor[i] == num_digitando):
        print("encontrou!")