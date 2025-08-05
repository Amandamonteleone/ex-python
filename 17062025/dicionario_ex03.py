alunos={}
media=0
for i in range (1,4):
    aluno=input("Digite o nome do aluno?:")
    notas=float(input("Digite sua nota:"))
    alunos[aluno] = notas
    media += notas
print(f"A media da turma foi de : {media/3} ")
print(alunos)