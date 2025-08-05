quant_acertos = 0
quant_erros = 0
i = int(input('que número você deseja treinar a tabuada?: '))
print(f'qual a resposta da conta da multiplicação do numero informado {i} por: ')
for y in range (1, 11):
    resposta = int(input(f'{i} x {y} = '))
    if resposta == i*y:
        print('resposta correta!')
        quant_acertos = quant_acertos + 1
    else:
        print('você errou! a resposta certa é: ', i*y)
        quant_erros = quant_erros + 1
print('a quantidade de erros é: ', quant_erros)
if quant_acertos >= 8:
    print('a quantidade de acertos foi', quant_acertos)
    print('parabéns!!')
else:
    print('a quantidade de acertos foi: ', quant_acertos)
