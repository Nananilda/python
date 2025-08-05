nomearq = '20250729\\nomes.txt'
with open(nomearq, 'r') as arquivo:
    for i in range(1, 4):
        linha = arquivo.readline()
        print(f'{i}: {linha}')
