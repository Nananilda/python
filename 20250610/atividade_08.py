maior = 0
menor = 999999
media = 0
soma = 0
for i in range(1, 8):
    numero = int(input(f'digite o numero {i}: '))
    if numero > maior:
        maior = numero
    if numero < menor:
        menor = numero
    soma = soma + numero
media = soma/7
print('sua média é: ', media)
print('o maior número é: ', maior)
print('o menor número é: ', menor)
