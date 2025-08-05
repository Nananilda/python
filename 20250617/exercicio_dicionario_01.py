lista = {
    'maca': 'apple',
    'pera': 'pear',
    'amiga': 'friend',
    'sim': 'yes',
    'não': 'no'
}
print(lista.keys())
print('digite "fim" para parar')
while True:
    palavra = input('digite uma palavra: ').lower()
    if palavra == 'fim':
        break
    if palavra in lista:
        print(f'a tradução da palavra {palavra} é {lista[palavra]}')
    else:
        print(f'a palavra {palavra}, não está na lista')
