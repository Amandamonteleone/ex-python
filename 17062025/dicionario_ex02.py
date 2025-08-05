preços={}
for i in range (1,4):
    fruta=input("Qual fruta voce deseja colocar no cadastro?:")
    preco=float(input("Qual o preço da fruta por quilo?:"))
    preços[fruta] = preco
print(f"Seu cadastro ficou assim: {preços}")