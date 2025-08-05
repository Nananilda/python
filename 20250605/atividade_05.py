idade_h = 0
idade_m = 0
quantidade_m = 0
quantidade_h = 0
for i in range(1, 6):
    idade = int(input(f'qual a idade da pessoa {i}?: '))
    genero = input(f'qual o gênero da pessoa {i}? (h para homem e m para mulher): ').lower()
    if genero == 'm':
            idade_m = idade_m + idade
            quantidade_m = quantidade_m + 1
    else:
            idade_h = idade_h + idade
            quantidade_h = quantidade_h + 1
idade_media_molheres = idade_m/quantidade_m
print('a idade media das mulheres é: ', idade_media_molheres)
idade_media_homens = idade_h/quantidade_h
print('a idade média dos homens é: ', idade_media_homens)
mediatotal = (idade_m + idade_h)/5
print('a idade média do grupo é ', mediatotal)
