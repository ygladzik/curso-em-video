print('GERENCIADOR DE PAGAMENTOS')

produto = float(input('Digite o valor do produto: '))

print('''FORMA DE PAGAMENTO''')

print('\n[1] - Á vista dinheiro ou cheque (10% DE DESCONTO)')
print('[2] - Á vista no cartão (5% DE DESCONTO)')
print('[3] - Até 2x no cartão')
print('[4] - 3x ou mais no cartão (20% DE JUROS)')
opcao = int(input('\nDigite a opção: '))

if opcao == 1:
    total = produto - (produto * 0.10)
    print('Seu produto custa R$ {:.2f}'.format(total))
elif opcao == 2:
    total = produto - (produto * 0.05)
    print('Seu produto custa R$ {:.2f}'.format(total))
elif opcao == 3:
    total = produto / 2
    print('Seu produto custa R$ {:.2f}, e cada parcela custa R$ {:.2f}'.format(produto, total))
elif opcao == 4:
    vezes = int(input('Digite em quantas vezes deseja pagar: '))
    parcela = (produto + (produto * 0.20)) / vezes
    total = produto + (produto * 0.20)
    print('Seu produto custa R$ {:.2f}, em {}x cada parcela custa R$ {:.2f}'.format(total, vezes, parcela))
else:
    print('Opção invalida!')
