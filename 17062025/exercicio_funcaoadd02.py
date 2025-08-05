def menu():
        print("Bem-vindo ao menu‼️: \n1-Calcular bhaskara \n2-Calcular area do trabalho \n3-Calcular volume do clube \n4-Sair❌")
while True:
    print()
    menu()
    op=int(input("Selecione:  "))
    if op==1:
            a=float(input('Digite A: '))
            if a==0:
                 print('Equação inválida!🚫')
                 menu()
            else:
                b=float(input('Digite B '))
                c=float(input('Digite c: '))
                delta=b**2-4*a*c
                if delta<0:
                     print('Esta equação não possui raizes!❌')
                else:
                    raizdelta=delta**0.5
                    x1=((-1*b)+raizdelta)/2*a
                    x2=((-1*b)-raizdelta)/2*a
                    print(f'A={a} | B={b} | C={c} | DELTA={delta} | RAIZ DE DELTA={raizdelta} | X1={x1} | X2={x2}')
    elif op==2:
        L=float(input('Digite o lado do quadrado: '))
        area=L**2
        print(f'Um quadrado de lado {L} tem como área: {area}')
    elif op==3:
        x=float(input('Digite o lado do cubo: '))
        volume=x**3
        print(f'Um cubo de lado {x} tem como volume: {volume}')
    elif op==4:
        break
    else:
        print('Opção inválida!🚫')
    replay=str(input('Deseja continuar? s/n: ')).lower()
    if replay!='s':
        break