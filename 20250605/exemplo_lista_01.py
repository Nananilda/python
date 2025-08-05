lista = [4, 5, 3, 5]
print('lista inicial: ', lista)
lista.append(2)
print('acrescenta um item (2) na lista: ', lista)
lista.insert(2, -3)
print('coloca um item na posição (-3) e empurra o anterior (2): ', lista)
lista.remove(4)
print('remove um numero (4) da lista: ', lista)
lista.sort()
print('ordena a lista em ordem crescente: ', lista)
lista.reverse()
print('ordena a lista em ordem decrescente: ', lista)

qnt = lista.count(5)
print('mostra a quantidade de um item (5) na lista: ', qnt)
exc = lista.pop()
print('tira o ultimo item da lista (tira a posição, no caso o ultimo item): ', lista)
print('item removido da lista: ', exc)
del lista [2]
print('tira o item de determinada posição da lista (posição 2)', lista)
#Os itens da lista são numerados a partir do zero
del lista[2:5]
print('deleta da posição 2 até a 5 (intervalo de 2 a 5): ', lista)
lista.clear()
print('limpa a lista: ', lista)
