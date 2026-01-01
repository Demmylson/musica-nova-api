def tela_letra():
    print("Digite a letra da música (ENTER para finalizar):")
    linhas = []
    while True:
        linha = input()
        if linha.strip() == "":
            break
        linhas.append(linha)
    return "\n".join(linhas)
