nome = str(input('qual seu nome?: '))
idade = int(input('qual sua idade?: '))
if idade < 18: 
    print('você não pode dirigir')
else:
    veiculo = str(input('você tem algum veículo? (s/n): '))
    if veiculo == "s" or veiculo == "S":
        cnh = str(input('você tem CNH? (s/n): '))
        if cnh == 's' or cnh == 'S':
                print('parabéns! você esta dentro da lei e você pode dirigir!')
        else:
                print('você precisa ter CNH para dirigir!')
    else:
        cnh2 = str(input('você tem CNH? (s/n): '))
        if cnh2 == 's' or cnh2 == 'S':
                print('você precisa de um veículo!')
        else:
                print('você precisa de um veículo e uma CNH!')
