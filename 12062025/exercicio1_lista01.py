nova = []
soma=0
multi=1
maior=0
menor= 999999
while True:
    num = int(input("Digite um numero inteiro(0 para sair):"))
    if num ==0:
        break
    nova.append(num)
    soma=soma+num
    multi=multi*num
    if num > maior:
        maior = num
    if num < menor :
        menor = num
print(f"Os numeros digitados foram: {nova}")
print(f"A soma de todos os numeros foram: {soma}")
print(f"A multiplicação dos numeros foi: {multi} ")
print(f"O numero maior foi: {maior}, E o numero menor foi: {menor}")



