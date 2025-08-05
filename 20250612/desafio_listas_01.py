lista = []
lista_par = []
lista_impar = []
while True:
    print('para sair, digite 0')
    num = int(input('digite um número: '))
    if num == 0:
        break
    else:
        lista.append(num)
        lista.sort()
for i in lista:
    if i%2 == 0:
        lista_par.append(i)
        lista_par.sort()
    else:
        lista_impar.append(i)
        lista_impar.sort()
soma = sum(lista)
print('a soma dos números da primeira lista é:')
print(soma)
print('a primeira lista é:')
print(lista)
print('a segunda lista (pares) é:')
print(lista_par)
print('a terceira lista (ímpares) é:')
print(lista_impar)
