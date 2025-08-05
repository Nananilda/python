#declarando um dicionario
supermercado = {
    'cafe': 15.00,
    'achocolatado': 10.00,
    'pao': 4.00,
    'arroz': 10.00
}
#imprimindo os itens
print('**'*30)
for chave, valor in supermercado.items():
    print(f'O {chave} custa R$ {valor}')
#escolhendo produto
print('**'*30)
while True:
    produto = input('informe o produto a ser pesquisado (escreva "fim" para sair): ').lower()
    if produto == 'fim':
        break
    if produto in supermercado:
        print(f'o produto {produto} custa R$ {supermercado[produto]}')
    else:
        print(f'o produto {produto} não foi encontrado')