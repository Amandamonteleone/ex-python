soma=0
maior=0
menor= 999999
for i in range(7):
    num = int(input("Digite algum valor:"))
    if num > maior:
        maior = num
    if num < menor :
        menor = num
    soma += num
print("O maior valor foi: {}".format(maior))
print("O menor numero foi: {}".format(menor))
print("As medias foram: {}".format(soma/7))