def soma(n1,n2):
    soma= n1+n2
    return soma
#FUNCAO SUBTRAÇÃO
def subtracao(n1,n2):
    sub= n1-n2
    return sub
#FUNÇAO MULTIPLICAÇÃO
def multiplicacao(n1,n2):
    multi= n1*n2 
    return multi
#FUNÇÃO DIVISÃO
def divisao(n1,n2):
    divi= n1/n2
    return divi
#FUNCAO RESTO DE DIVISAO
def restodiv(n1,n2):
    resto=n1%n2
    return resto
#FUNCAO VALOR INTEIRO DA DIVISAO
def intdiv(n1,n2):
    intd=int(n1/n2)
    return intd
#FUNCAO RAIZ QUADRADA
def raizquad(n):
    raiz=n**0.5
    return raiz
#FUNCAO EXPONENCIAL
def exponencial(n1,n2):
    expo=n1**n2
    return expo
#CODIGO PRINCIPAL
while True:
    print('Bem vindo a calculadora! \n')
    print('SELECIONE A OPERAÇÃO: ')
    print("1-SOMA \n2-SUBTRAÇÃO \n3-MULTIPLICAÇÃO \n4-DIVISÃO \n5-RESTO DE DIVISÃO \n6-VALOR INTEIRO DA DIVISÃO \n7-RAIZ QUADRADA \n8-EXPONENCIAL")
    op=int(input(''))
    if op==7:
        num1=float(input('Digite o número: '))
        print(f'A raiz quadrada de {num1} é igual a {raizquad(num1)}')
    else:
        num1=float(input('Digite um número: '))
        num2=float(input('Digite o segundo número: '))
        if op == 1:
            print(f'A operação {num1} + {num2} é igual a {soma(num1,num2)}')
        elif op == 2:
            print(f'A operação {num1} - {num2} é igual a {subtracao(num1,num2)}')
        elif op == 3:
            print(f'A operação {num1} X {num2} é igual a {multiplicacao(num1,num2)}')
        elif op==4:
            print(f'A operação {num1} : {num2} é igual a {divisao(num1,num2)}')
        elif op==5:
            print(f'O resto da operação {num1} : {num2} é igual a {restodiv(num1,num2)}')
        elif op==6:
            print(f'o valor inteiro da operação {num1} : {num2} é igual a {intdiv(num1,num2)}')
        elif op==8:
            print(f'A operação {num1} ^ {num2} é igual a {exponencial(num1,num2)}')
        else:
            print('Tente novamente, houve um erro!')
    replay=str(input('\nDeseja realizar outra operação? s/n: ')).lower()
    if replay!='s':
        break


