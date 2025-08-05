#nome do arquivo
nome_do_arquivo = '20250729\\exemplo.txt'
with open(nome_do_arquivo, 'w') as arquivo:
#escrevendo o arquivo
    arquivo.write('Hello, SESI!\n')
    arquivo.write('Segunda linha de texto\n')

#adicionando a um arquivo
with open(nome_do_arquivo, 'a') as arquivo:
    arquivo.write('linha adicionada ao final do arquivo. \n')

#abrindo o arquivo como somente leitura
with open(nome_do_arquivo, 'r') as arquivo:
    #lendo o conteudo do arquivo
    conteudo = arquivo.read()

#imprimindo o arquivo
print(conteudo)

