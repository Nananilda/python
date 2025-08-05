altura = float(input('qual sua altura? (em metros): '))
peso = float(input('qual é o seu peso? (em quilos): '))
imc = peso/(altura*altura)
print(f'o seu IMC (índice de massa corporal) é {imc:.2f}')
