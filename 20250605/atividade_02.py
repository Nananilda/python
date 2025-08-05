frase = input('escreva uma frase: ').lower()
vogal  = 'a', 'e', 'i', 'o', 'u'
quant = 0
for contador in frase:
    if contador in vogal:
        quant = quant + 1
print(f'a quantidade de vogal(is) na frase é: {quant}') 
