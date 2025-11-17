print('+' * 20)
print('PRODUTOS')
print('+' * 20)

total = 0
mil = 0
menor = 0
cont = 0
barato = ''

while True:
    produto = str(input('Qual o nome do produto? '))
    preco = float(input('Qual o preço do produto? '))
    print('-' * 20)
    op = str(input('Deseja continuar? [S/N] ')).strip().upper()[0]
    total += preco
    cont += 1

    if preco > 1000:
        mil += 1

    if cont == 1 or preco < menor:
        menor = preco
        barato = produto

    if op == 'N':
        break
    elif op != 'S' and op != 'N':
        print('Resposta inválida. Tente novamente.')
        print('-' * 30)
print(f'O total gasto foi de R${total:.2f}')
print(f'Existem {mil} produtos com mais de R$1000.00')
print(f'O nome do produto mais barato é {barato} ele custa {menor:.2f}')