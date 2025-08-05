lista = []
quantidade = 0
while True:
    print('-digite 0 para parar-')
    palavra = input('digite uma plavra: ').lower()
    if palavra == '0':
        break
    else:
        lista.append(palavra)
qual = input('qual palavra você deseja contar?: ').lower()
if qual in lista:
    quantidade = lista.count(qual)
    print('a quantidade de vezes que essa palavra foi informada é: ', quantidade)
else:
    print('essa palavra não foi informada!')
