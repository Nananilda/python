#Somando números do intervado informado limitando o maior número
inicio = int(input('informe o primeiro número: '))
fim = int(input('informe o número final: '))
salto = int(input('infrome o salto :'))
texto = 'cálculo: '
soma = 0
for numero in range(inicio, fim, salto):
    soma = soma + numero
    texto = texto + str(numero)
    if numero > 50:
        texto = texto + '\n Passou de 50'
        break 
    if numero != fim-1:
        texto = texto + ' + '
print(f'{texto}')
print(f'soma: {soma}')
