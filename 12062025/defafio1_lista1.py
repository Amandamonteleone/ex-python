nova = []
supernova=[]

while True:
    num = int(input("Digite um numero inteiro(0 para sair):"))
    if num ==0:
        break
    nova.append()
seminova = []
for num in nova:
    if nova.count(num)>= 2:
        if num not in seminova:
            seminova.append(num)
    else:
        supernova.append(num)
nova.sort()
seminova.sort()
supernova.sort()
print(f"NUMEROS IMPARES total:")
print(f"NUMEROS PARES total:")
print(f"Numweros sem repetição: {supernova}")