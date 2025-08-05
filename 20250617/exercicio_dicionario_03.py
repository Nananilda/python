lista = {}
soma_notas = 0
for i in range(1,4):
    nome = input(f'qual o nome od aluno {i}: ')
    nota = float(input(f'qual a nota do aluno {i}: '))
    lista[nome] = nota
    soma_notas = soma_notas + nota
media = soma_notas/3
print('a média de notas da turma é: ', media)
for nome, nota in lista.items():
    print(f'a nota do aluno {i} de nome {nome} é {nota}')
