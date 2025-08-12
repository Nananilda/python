nomearq = '20250731\\presenca.txt'

from datetime import datetime
import os

def presenca():
    while True:
        nome = input('digite o nome do aluno (ou "sair" para encerrar): ')
        if nome.lower() == 'sair':
            break
        agora = datetime.now()
        data_hora = agora.strftime('%d/%m/%Y %H:%M:%S')
        with open(nomearq, 'a') as arquivo:
            arquivo.write(f'{nome} - {data_hora}\n')
        print('presença registrada com sucesso!')
        
def ver_lista():
    total = 0
    if not os.path.exists(nomearq):
        print('nenhuma presença registrada ainda')
        return
    print('\n--- lista de presença ---')
    with open(nomearq, 'r') as arquivo:
        for linha in arquivo:
            print(linha)
            total = total + 1
    print(f'\ntotal de presencas registradas: {total}')

def menu():
    while True:
        print('\n--- sistema de presença ---')
        print('1 - registrar Presença')
        print('2 - ver Lista de Presença')
        print('3 - sair')
        escolha = input('escolha uma opção: ')
        if escolha == '1':
            presenca()
        elif escolha == '2':
            ver_lista()
        elif escolha == '3':
            break
        else:
            print('opção inválida, tente novamente.')
menu()