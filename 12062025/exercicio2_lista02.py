nova = []
while True:
    palavra =(input("Digite uma palavra (0 para sair):"))
    if palavra=="0":
        break
    nova.append(palavra)
rep=str(input("Qual palavra que vc gostaria de saber quantas vezes tem?"))
qnt = nova.count(rep)
print(f"O numeros de vezes dessa palavra foi: {qnt}")

