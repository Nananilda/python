temperatura = 0
quant_normal = 0
quant_febril = 0
quant_febre = 0
quant_alta = 0
soma_total = 0
somat_normal = 0
somat_febril = 0 
somat_febre = 0
somat_alta = 0
while True:
    temperatura = float(input('qual a temperatura (em C°)?: '))
    print('digite 0 para parar')
    if temperatura == 0:
        break
    else:
        if (temperatura <= 37.2):
            print('temperatura normal!')
            quant_normal += 1
            somat_normal = somat_normal + temperatura
        elif (temperatura >= 37.3) and (temperatura <= 38):
            print('estado febril!')
            quant_febril += 1
            somat_febril = somat_febril + temperatura
        elif (temperatura >= 38.1 ) and (temperatura <= 39):
            print('febre!')
            quant_febre += 1
            somat_febre = somat_febre + temperatura
        elif temperatura > 39: 
            print('febre alta!')
            quant_alta += 1
            somat_alta = somat_alta + temperatura
quant_total = quant_normal + quant_febril + quant_febre + quant_alta
soma_total = somat_normal + somat_febril + somat_febre + somat_alta
media_geral = soma_total/quant_total
print('-quantidade-')
print('a quantidade de pessoas analizadas foram: ', (quant_normal + quant_febril + quant_febre + quant_alta))
print('na categoria "temperatura normal" foram: ', quant_normal)
print('na categoria "estado febril" foram: ', quant_febril)
print('na categoria "febre" foram: ', quant_febre)
print('na categoria "febre alta" foram: ', quant_alta)
print('')
print('-média-')
print(f'a média de temperatura geral é {media_geral:.2f}')
print(f'na categoria "temperatura normal" foram: {(somat_normal/quant_normal):.2f}')
print(f'na categoria "estado febril" foram: {(somat_febril/quant_febril):.2f}')
print(f'na categoria "febre" foram: {(somat_febre/quant_febre)}')
print(f'na categoria "febre alta" foram: {(somat_alta/quant_alta):.2f}')
