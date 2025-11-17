temp = []
pares = []
impares = []

for c in range(0, 7):
    temp.append(int(input(f'Digite o {c + 1}º valor: ')))
    if temp[c] % 2 == 0:
        pares.append(temp[c])
    else:
        impares.append(temp[c])

print('-=' * 30)

temp.sort()
pares.sort()
impares.sort()

print(f'Os valores digitados foram: {temp}')
print(f'Os valores pares digitados foram: {pares}')
print(f'Os valores ímpares digitados foram: {impares}')


