nomearq = '20250731\\presenca.txt'
import os 
def listapresensa(op1):
    with open(nomearq, 'a') as arquivo:
        input('tem mais algum nome?: (s/n)')
        if input == 'n': 
            break
        else: 
            nome = input('digite um nome: ')
            arquivo.write(nome)

#Já possui uma lista de preseça, if else
#menu (sistema de presença, registrar presença, ver lista de presença, sairy)