print("------ Menu de opção ------")
print("1 - Circulo")
print("2 - Triangulo")
print("3 - Quadrado")
opcao = int(input("digite uma opção: "))

match opcao:
    case 1:
        print("⭕")
    case 2:
        print("🔺")
    case 3:
        print("⏹️")
    case _:
        print("opção invalida")
