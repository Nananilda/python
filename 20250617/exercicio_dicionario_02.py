lista = {}
for i in range(1,4):
    fruta = input(f'digite o nome da fruta {i}: ')
    valor = float(input('digite o valor desta fruta: '))
    lista[fruta] = valor
for fruta, valor in lista.items():
    print(f'O/a {fruta} custa R${valor}')
