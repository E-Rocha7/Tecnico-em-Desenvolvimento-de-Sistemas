#Sistema de cadastro de usuaros e produtos
#o sistema devera permitir:
#cadastras
#listar
#deletar

#criação das listas
usuarios = []
produtos = []

#-----------------------------
#----------------------função menu usuarios------------
def menu_usuarios():
    opcao_menu_usuario = 0

    while(opcao_menu_usuario != 4):
        print()
        print("----------menu usuario -------")
        print("1 - cadastrar usuario")
        print("2 - listar usuario")
        print("3 - deletar usuario")
        print("4 - voltar")

        opcao_menu_usuario = int(input("escolha uma opção: "))

        match opcao_menu_usuario:
            #cadastar usuario
            case 1:
                nome = input("digite o nome: ")
                telefone = input("digite o telefone: ")
                email = input("digite o email: ")

                #criação do json de usuraios (chave : valor)
                usuario = {
                        "nome": nome,
                        "telefone": telefone,
                        "email": email
                }

                #adcionar o json no array
                usuarios.append(usuario)
                print(f"usuario{usuario['nome']} cadstro com sucesso")
            #listar usuarios
            case 2:
                print("\n lista de usuarios: " )

                if(len(usuarios)== 0):
                    print("Nenhum usuario encontrado")
                else:
                    for usu in usuarios:
                        print("-----------")
                        print("Nome: " , usu["nome"])
                        print("Telefone: " , usu["telefone"])
                        print("Quantidade: ", usu["quantidade"])
                        print("Valor: ", usu["valor"])
            #deletar usuario
            case 3:
                nome_deletar = input("digite o  nome do usuario que deseja deletar:")
                encontrado = False

                for usu in usuarios:
                    if(usu["nome"] == nome_deletar):
                        usuarios.remove(usu)
                        encontrado = True
                        print("usuario removido com sucesso")

                if(encontrado == False):
                    print("Usuario não encontrado")

            #voltar ao menu principal
            case 4:
                print("Volatndo ao menu principal...")
                break
#----------------------função menu produtos------------
def menu_produtos():
    opcao_menu_produto = 0

    while(opcao_menu_produto != 5):
        print()
        print("----------menu produto -------")
        print("1 - cadastrar produto")
        print("2 - listar produto")
        print("3 - deletar produto")
        print("4 - calcular Total")
        print("5 - voltar")

        opcao_menu_produto = int(input("escolha uma opção: "))

        match opcao_menu_produto:
            #cadastar produto
            case 1:
                nome = input("digite o nome: ")
                descricao = input("digite a Descrição: ")
                quantidade = int(input("digite o quantidade: "))
                valor = float(input("Digite o valor"))

                #criação do json de usuraios (chave : valor)
                produto = {
                        "nome": nome,
                        "descricao": descricao,
                        "quantidade": quantidade,
                        "valor":valor
                }

                #adcionar o json no array
                produtos.append(produto)
                print(f"usuario{produto['nome']} cadstro com sucesso")
            #listar usuarios
            case 2:
                print("\n lista de produtos: " )

                if(len(usuarios)== 0):
                    print("Nenhum produto encontrado")
                else:
                    for pro in produtos:
                        print("-----------")
                        print("Nome: " , pro["nome"])
                        print("descricao: " , pro["descricao"])
                        print("": " , pro["email"])
            #deletar usuario
            case 3:
                nome_deletar = input("digite o  nome do produto que deseja deletar:")
                encontrado = False

                for pro in produtos:
                    if(pro["nome"] == nome_deletar):
                        produtos.remove(pro)
                        encontrado = True
                        print("produtos removido com sucesso")

                if(encontrado == False):
                    print("Produto não encontrado")

            #voltar ao menu principal
            case 5s:
                print("Volatndo ao menu principal...")
                break


#-------------------------------
#-----------menu principal----------------
opcao_menu = 0
while(opcao_menu != 3):
    print("------menu - Sistema de cadastro -------")
    print("opções: ")
    print("1 - Usuarios")
    print("2 - Produtos")
    print("3 - Sair")
    opcao_menu = int(input("Escolha uma opção: "))

    match opcao_menu:
        #menu usuario
        case 1:
            menu_produtos()
        case 2:
            print("produtos")
        case 3:
            print("até logo")
        case _:
            print("opção invalida")


