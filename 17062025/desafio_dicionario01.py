contatos={}
while True:
    nome=input("Digite o nome que queira (ou 'fim' para sair):")
    if nome=="fim":
        break
    telefone=float(input("Digite o numero de telefone:"))
    email=input("Digite o email:")
    contatos[nome]=[telefone,email]
for nome,(telefone, email) in contatos.items():
    print(f" Nome:{nome} | Telefone: {telefone} | Email: {email} .")
