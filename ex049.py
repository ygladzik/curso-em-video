print('TABUADA')

valor = int(input('Digite um valor para ver a tabuada: '))


for c in range(11):
    res = valor * c
    print('{}  x {:2} = {}'.format(valor, c, res))