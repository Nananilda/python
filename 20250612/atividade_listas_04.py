import random
nomes = []
sorteados = []
while True:
    print('-digite "0" para parar-')
    nome = input('digite um nome: ').lower()
    if nome == '0':
        break
    nomes.append(nome)
while len(nomes):
    sorteado = random.choice(nomes)
    sorteados.append.remove(sorteado)
    nomes.remove(sorteado)
print(sorteados)
