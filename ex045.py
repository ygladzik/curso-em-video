from random import random, randint

print('PEDRA, PAPEL E TESOURA')

print('[ 1 ] PEDRA')
print('[ 2 ] PAPEL')
print('[ 3 ] TESOURA')
opcao = int(input('\nQual a sua jogada? 3'))
itens = ('PEDRA', 'PAPEL', 'TESOURA')
computador = randint(0, 2)

if opcao == 1:
    print('\n\nVocê escolheu Pedra!')
    print('O computador escolheu {}'.format(itens[computador]))
    if computador == 0:
        print('\nEmpate!')
    elif computador == 1:
        print('\nVocê perdeu!')
    else:
        print('\nVocê GANHOU!!!')
elif opcao == 2:
    print('\n\nVocê escolheu Papel!')
    print('O computador escolheu {}'.format(itens[computador]))
    if computador == 0:
        print('\nVocê GANHOU!!!')
    elif computador == 1:
        print('\nEmpate!')
    else:
        print('\nVocê perdeu!')
elif opcao == 3:
    print('\n\nVocê escolheu Tesoura!')
    print('O computador escolheu {}'.format(itens[computador]))
    if computador == 0:
        print('\nVocê perdeu!')
    elif computador == 1:
        print('\nVocê GANHOU!!!')
    else:
        print('\nEmpate!')
else:
    print('Opção inválida')
