def exportar_mp3(conteudo):
    with open("musica_nova_resultado.txt", "w", encoding="utf-8") as f:
        f.write(conteudo)
    print("✔ Música exportada com sucesso (arquivo musica_nova_resultado.txt criado)")
