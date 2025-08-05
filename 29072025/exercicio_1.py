nome_do_arquivo = "29072025\\ nome.txt"
with open(nome_do_arquivo, "w") as arquivo:
    for i in range(3):
        nome = input(f"Digite o nome que deseja {i+1}:")
        arquivo.write(nome + "\n")
# ler o arquivo
with open(nome_do_arquivo, "r") as arquivo:
    conteudo = arquivo.read()
    print("Conteudo do arquivo nome.txt")
    print(conteudo)