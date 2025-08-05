lista1 = []
lista2 = []
lista3 = []
while True:
    print('-digite 0 para sair-')
    numero = int(input('digite um número inteiro: '))
    if numero == 0:
        break
    else:
        lista1.append(numero)
        lista1.sort()

for i in lista1:
    if lista1.count(i) > 1:
        lista2.append(i)
        lista2.sort()
    else:
        lista3.append(i)
        lista3.sort()  
print('a sua lista original é:')
print(lista1)
print('')
print('a lista contendo os numeros que se repetem é:')
print(lista2)
print('')
print('a lista contendo os numeros que não se repetem é:')
print(lista3)
