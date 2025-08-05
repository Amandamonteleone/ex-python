while True:
 print("Vamos testar uma coisa?")
 nome=input("Digite o seu nome:")
 senha=input("Digite uma senha para vc:")
 if senha == nome :
    print(f"Sua senha está incorreta, vamos refazer?:")
 else:
    print("Parabens, sua senha esta correta!")
 break 