
altura=float(input("Qual altura do seu reservatorio em centimetros?"))
largura=float(input("Qual a largura do reservatorio em centimetros?"))
comprimento=float(input("Qual comprimento do reservatorio em centimetros?"))
consumo=float(input("Qual o consumo medio em litros gastos?"))
capacidade=(altura*largura*comprimento)/1000
autonomia=(capacidade /consumo)
print(f"A capacidade total do seu reservatorio em litros é {capacidade}" )
print("Sua autonomia é de" ,str(autonomia))
if autonomia < 2 :
    print("Seu consumo é elevado")
elif autonomia >= 2 and autonomia <= 7 :
    print("Seu consumo é moderado")
elif autonomia > 7 :
    print("Seu consumo é reduzido")    
