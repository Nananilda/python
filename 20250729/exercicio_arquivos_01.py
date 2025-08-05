nomearq = '20250729\\nomes.txt'
with open(nomearq, 'w') as arquivo:
    for i in range(1,4):
        arquivo.write(input(f'digite o nome {i} : '))
        arquivo.write('\n')
