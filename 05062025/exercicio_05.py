media_homem=0
media_mulher=0
media_grupo=0
quantidade_homem=0
quantidade_mulher=0
for i in range (5):
    idade = int(input("Digite sua idade:"))
    sexo=(input("Digite seu sexo (M/F):")).lower()
    if sexo == "m" :
        media_homem += idade
        quantidade_homem += 1
    elif sexo == "f":
        media_mulher += idade
        quantidade_mulher += 1
    media_grupo = media_mulher+media_homem
    if i == 4 :
       print("A media do homem é {}".format(media_homem/quantidade_homem))
       print("A media da mulher é {}".format(media_mulher/quantidade_mulher))
       print("A media do grupo é {}".format(media_grupo/5))
        
 