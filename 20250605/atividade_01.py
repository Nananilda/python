letra = input('escreva uma letra: ').lower()
consoante = 'b', 'c', 'd', 'f', 'g', 'h', 'j', 'k', 'l', 'm', 'n', 'p', 'q', 'r', 's', 't', 'v', 'w', 'x', 'y', 'z'
vogal  = 'a', 'e', 'i', 'o', 'u'
if letra in vogal: 
    print(f'sua letra {letra} é uma vogal!')
elif letra in consoante:
    print(f'sua letra {letra} é uma consoante!')
else:
    print(f'sua letra {letra} é um símbolo!')
