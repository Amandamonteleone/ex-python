pasta= "nome.txt"
copia= "copia.txt"
print("Os nomes escritos no arquivo nome.txt para o arquivo copia.txt")
with open(pasta, "r") as arquivo:
    conteudo = arquivo.read()
with open(copia, "w") as arquivo:
    arquivo.write(conteudo)