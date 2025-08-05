while True:
    nome = input('qual seu nome?: ')
    senha = input('qual sua senha (em caracteres): ')
    if senha in nome:
        print('a sua senha não pode ser seu nome')
    else:
        print('tudo certo!')
        break
