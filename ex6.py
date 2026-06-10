def gerar_resumo(tipo, valor):
    print("tipo de ingresso: ", tipo)
    print("valor do inresso: ",valor)

nome = input("digite o seu nome:")
print("--- Menu ingresso: ---")
print("1 - normal ")
print("2 - estudante ")
print("3 - idoso ")
opcao = int(input("digite a opção do ingesso: "))

match opcao:
    case 1:
        gerar_resumo("normal" , 30)
    case 2:
        gerar_resumo("estudante", 10)
    case 3:
        gerar_resumo("idoso" , 20)
    case _:
        print("opção invalida")