print('==========COMPARADOR DE NÚMEROS==========')

n1 = int(input('Digite o primeiro número: '))
n2 = int(input('Digite o segundo número: '))

if n1 > n2:
    print('O primeiro número {} é o maior que o segundo {}'.format(n1, n2))
elif n1 < n2:
    print('Segundo valor {} é maior que o primeiro {}'.format(n2, n1))
else:
    print('Os dois números são iguais, não é possível comparar')
