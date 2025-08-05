nomearq = '20250731\\nomenota'
while True:
    print('digite sair (no nome) para parar')
    nome = input('digite o nome: ').lower()
    if nome == 'sair':
        break
    else:
        nota = float(input('digite a nota?: '))
        with open (nomearq, 'a') as arquivo:
            arquivo.write('nome = nota\n')
            arquivo.write(f'{nome} = {nota}\n')
