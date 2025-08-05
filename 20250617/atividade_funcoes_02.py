import math
def bhaskara1(num1, num2, num3):
    delta = num2**2 - 4 * num1 * num3
    if delta < 0:
        return 'delta negativo, não possuí raízes reais.'
    else:
        raiz_delta = math.sqrt(delta)
        x1 = (-num2 + raiz_delta) / (2 * num1)
        x2 = (-num2 - raiz_delta) / (2 * num1)
        return x1, x2
def areaq(num1):
    area = num1 ** 2
    return area
def volumec(num1, num2, num3):
    volume = num1 * num2 * num3
    return volume
print('-------- bem vindo ao menu -------')
print('1. calcular Bhaskara             ')
print('2. calcular área do quadrado     ')
print('3. calcular volume do cubo/prisma')
print('4. sair do programa              ')
print('----------------------------------')
op = int(input('digite uma opção: '))
if op == 1 or op == 3:
    print('para este cálculo você precisa de 3 números!')
    num1 = float(input('digite o primeiro número: '))
    num2 = float(input('digite o segundo número: '))
    num3 = float(input('digite o terceiro número: '))
else:
    num1 = float(input('digite o número: '))
if op == 1:
    print('o resultado do cálculo de bhaskara é: ', bhaskara1(num1, num2, num3))
elif op == 2:
    print('o resultado da área do quadrado é: ', areaq(num1))
elif op == 3:
    print('o resultado do volume do cubo/prisma é:', volumec(num1, num2, num3))
elif op == 4:
    print('você saiu do programa!')
else:
    print('comando inválido')
