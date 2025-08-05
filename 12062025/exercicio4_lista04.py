import random
nova = []
topzera= []
while True:
    palavra =(input("Digite os nomes para sorteio (0 para sair):"))
    if palavra=="0":
        break
    nova.append(palavra)
while nova:
    ganhou=random.choice(nova) 
    topzera.append(ganhou)
    nova.remove(ganhou)
print(topzera)
