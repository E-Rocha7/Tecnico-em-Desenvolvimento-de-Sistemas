opcao = int(input("digite a opção da corrida (1, 2 ou 3: )"))
 
 #classificação usando match/case
match opcao:
    case 1:
        print("categoria escolhida: econômico")
    case 2:
        print("categoria escolhida: conforto")
    case 3:
        print("categoria escolhida: luxo")
    case _:
        print("erro: opção invalida.")
    
    