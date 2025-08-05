lista_contatos = {}
while True:
    nome = input('digite o nome da pessoa: ').lower()
    if nome == 'fim': 
        break
    telefone = int(input('digite o telefone da pessoa: '))
    email = input('digite o email: ')
    lista_contatos[nome] = [telefone, email]
for nome, (telefone, email) in lista_contatos.items():
    print(f'nome: {nome} | telefone: {telefone} | e-mail: {email}')
