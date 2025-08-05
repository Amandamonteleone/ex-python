nome=input("Digite seu nome:")
idade=int(input("Digite sua idade:"))
if idade >=18:
 tem_carteira=input("Tem carteira? (s/n)")
 tem_veiculo=input("Possui veículo?(s/n)")


 if tem_carteira == "sim":
        if tem_veiculo == "sim":
            print("Pode dirigir")
        else:
            print("Voce precisa compra um carro")
 else:
        print("Precisa tirar carta")
else:
    print("Voce é muito jovem para dirigir")        