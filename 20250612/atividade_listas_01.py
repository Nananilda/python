maior = 0
menor = 999999
soma = 0
multiplicacao = 1
lista = []
while True:
    print('-digite 0 para sair-')
    numero = int(input('digite um número inteiro: '))
    if numero == 0:
        break
    else:
        lista.append(numero)
    if numero > maior:
            maior = numero
    if numero < menor:
            menor = numero
    soma = soma + numero
    multiplicacao = multiplicacao * numero
print('a sua lista é:')
print(lista)
print('a soma dos números informados é: ', soma)
print('a multiplicação dos numeros informados é: ', multiplicacao)
print('o maior número é: ', maior)
print('o menor número é: ', menor)
