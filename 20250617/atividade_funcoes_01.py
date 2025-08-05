import math
#funçao soma
def soma(n1, n2):
    soma = n1+n2
    return soma
#função subtração
def subtracao(n1, n2):
    sub = n1-n2
    return sub
#função multiplicação
def multiplicacao(n1,n2):
    mul = n1*n2
    return mul
#função divisão
def divisao(n1, n2):
    di = n1/n2
    return di
#função resto da divisão
def resto_divisao(n1, n2):
    resto_di = n1%n2
    return resto_di
#função divisão inteira
def inteiro_divisao(n1, n2):
    inteiro_di = n1//n2
    return inteiro_di
#função raiz quadrada
def raiz(n1, n2):
    raiz = math.sqrt(n1+n2)
    return raiz
#função exponencial
def exponencial(n1, n2):
    expo = n1**n2
    return expo
#codigo principal
print('bem vindo a calculadora')
num1 = int(input('digite o primeiro número: '))
num2 = int(input('digite o segundo número: '))
print('------------------------------------')
print('digite 1 para soma')
print('digite 2 para subtração')
print('digite 3 para multiplicação')
print('digite 4 para divisão')
print('digite 5 para o resto da divisão')
print('digite 6 para o valor inteiro da divisão')
print('digite 7 para a raiz quadrada da soma dos dois números')
print('digite 8 para elevar o número 1 ao número 2 (exponencial)')
print('------------------------------------')
op = int(input('digite o numero equivalente a operação:'))
if op == 1:
    print(f'o valor de soma {num1} + {num2} = {soma(num1,num2)}')
elif op == 2:
    print(f'o valor da subtração {num1} - {num2} = {subtracao(num1,num2)}')
elif op == 3:
    print(f'o valor da multiplicação {num1} x {num2} = {multiplicacao(num1, num2)}')
elif op == 4:
    print(f'o valor da divisão {num1} / {num2} = {divisao(num1, num2)}')
elif op == 5:
    print(f'o resto da divisão {num1} / {num2} = {resto_divisao(num1, num2)}')
elif op == 6:
    print(f'o valor inteiro da divisão {num1} / {num2} = {inteiro_divisao(num1, num2)}')
elif op == 7:
    print(f'o valor da raiz quadrada de {num1} + {num2} = {raiz(num1, num2)}')
elif op == 8:
    print(f'o valor do {num1} ^ {num2} = {exponencial(num1, num2)}')
else:
    print('comando invalido')
