pasta= "nome.txt"
print("Esses são os nomes que estão no arquivo nome.txt:  \n ")
with open(pasta, "r") as arquivos:
    conteudo= arquivos.read()
    print(conteudo)