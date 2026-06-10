animal = {
    "nome": input("digite o nome do animal: "),
    "especie": input("digite a especie do animal: "),
    "idade": int(input("digite a idade do animal: ")),
    "dono" : input("digite o nome do dono: "),

}

print("\n --- dados do animal ---")
print(f"nome: {animal['nome']}")
print(f"especie:{animal['especie']}")
print(f"idade:{animal['idade']} anos")
print(f"dono:{animal['dono']}")
