#função recebendo e retornando
def nomeDaFuncao(parametro):
    print('Essa função recebeu', parametro, 'como parametro. ')
    print('O tipo deste parâmetro, é:' , type(parametro))
    return "\nCurso de python é top demais!"
#CODIGO PRINCIPAL
valor= "teste"
print(nomeDaFuncao(valor))