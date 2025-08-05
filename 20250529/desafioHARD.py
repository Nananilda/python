aresta = float(input('qual a aresta do cubo? (em centímetros): '))
print('cubo regular: equilatero e equiângulo')
volume = aresta*aresta*aresta
print(f'a capacidade (volume) do reservatório é {volume} cm³')
vemlitros = volume/1000
print(f'a capacidade em litros é {vemlitros} m³/dia')
consumo = float(input('qual o consumo diario médio (em litros)?: '))
autonomia = vemlitros/consumo
print(f'a autonomia foi {autonomia} L')
if autonomia < 2:
    print('o consumo foi elevado!')
    print('(autonomia menor que dois dias)')
elif (autonomia >= 2) and (autonomia <= 7):
    print('o consumo foi moderado')
    print('(autonomia entre 2 e 7 dias)')
elif autonomia > 7:
    print('o consumo foi reduzido!')
    print('(autonomia maior que 7 dias)')
