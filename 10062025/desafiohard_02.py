n=int(input("Digite o numero desejado para treinar a tabuada:"))
acerto=0
erro=0
print(f"tabuada do {n}")
for i in range (1,11):
    pergunta=int(input(f"{i} X {n} =  "))
    if pergunta == i*n:
        print("  Parabens vc é top💥")
        acerto+=1
    else:
        print(f"ERROUUUU, a resposta é: {i*n} ")
        erro+=1
print(f"Voce teve um total de {acerto} acertos, e {erro} erros")
