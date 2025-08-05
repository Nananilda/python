#função recebendo e retornando parêmetro
def nome_da_funcao(parametro):
    print('esta função recebeu ', parametro, ' como parâmetro. ')
    print('o tipo desse parâmetro, é: ', type(parametro))
    return '\ncurso de python é top!'
#código principal
valor = 15
print(nome_da_funcao(valor))
