while True:
    sorvete = input('você gosta de sorvete?: ').lower()
    if sorvete == 'sim':
        print('resposta correta')
        print('- você tem bom gosto! -')
        break
    else:
        print('resposta incorreta, tente novamente')
        print('- você tem mau gosto -')
