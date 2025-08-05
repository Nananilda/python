#le o conteudo do nomes.txt e copie para um novo arquivo chamado copia.txt
nomearq = '20250729\\nomes.txt'
copiaarq = '20250729\\copia.txt'
with open(nomearq,'r') as arquivo:
    conteudo = arquivo.read()
with open(copiaarq,'a') as arquivo2:
    arquivo2.write(conteudo)
