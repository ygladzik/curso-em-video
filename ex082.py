numeros = []
pares = []
impares = []

while True:
    n = int(input('Digite um valor: '))
    if n not in numeros:
        numeros.append(n)
        print('Valor adicionado!')
    else:
        print('Valor duplicado, Digite novamente!')
    r = str(input('Quer continuar? [S/N] '))

    if r in 'Nn':
        break
for i, v in enumerate(numeros):
    if v % 2 == 0:
        pares.append(v)
    elif v % 2 == 1:
        impares.append(v)

print(f'Os números gerados na lista foram {numeros}')
print(f'Os valores pares da lista foram {pares}')
print(f'Os valores ímpares da lista foram {impares}')