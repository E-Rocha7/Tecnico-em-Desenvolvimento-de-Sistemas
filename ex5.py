matricula = {
    "nome": "enzo gabriel",
    "idioma":"mandarim",
    "nivel":"avançado",
    "mensalidade":10000
}

def mostrar_matricula(dados):
    print("--- DADOS DA MATRICULA ---")
    print(f"nome do aluno: {dados['nome']}")
    print(f"idioma escolhido: {dados['idioma']}")
    print(f"nivel: {dados['nivel']}")
    print(f"valor da mensalidade: r$ {dados['mensalidade']:}")

mostrar_matricula(matricula)
    
