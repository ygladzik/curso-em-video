print('MENU DE OPÇÕES')

n1 = int(input('Digite o primeiro valor: '))
n2 = int(input('Digite o segundo valor: '))

c = 0

while c != 5:
    print('[ 1 ] - somar')
    print('[ 2 ] - multiplicar')
    print('[ 3 ] - maior')
    print('[ 4 ] - Novos números')
    print('[ 5 ] - Sair do programa')
    c = int(input('\nEscolha uma opção: '))

    if c == 1:
        soma = n1 + n2
        print('A soma dos números {} e {} é {}'.format(n1, n2, soma))
    elif c == 2:
        multiplica = n1 * n2
        print('A multiplicação dos números {} e {} é {}'.format(n1, n2, multiplica))
    elif c == 3:
        if n1 > n2:
            maior = n1
        else:
            maior = n2
        print('O maior número entre {} e {} é {}'.format(n1, n2, maior))
    elif c == 4:
        print('Informe os números novamente.')
        n1 = int(input('Digite o primeiro valor: '))
        n2 = int(input('Digite o segundo valor: '))
    elif c == 5:
        print('Saindo do programa...')
    else:
        print('Opção inválida. Tente novamente.')
    print('=-=' * 10)
