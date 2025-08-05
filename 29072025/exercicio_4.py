lista= "nomes.txt"
with open(lista, "w") as arquivo:
    while True:
        nome = input(f"Digite o nome do aluno (digite 'sair' para sair):")
        if nome == 'sair' or nome == 'SAIR':
            break
        else:
            notas= int(input(f'Digite a nota do aluno :'))
            arquivo.write(nome)
            arquivo.write(f' = {notas}\n')
