print('Custo da Viagem')

dis = float(input('Qual a distância da viagem: '))

if dis <= 200:
    preco = dis * 0.50
    print('Sua viagem será de {:.2f}km.'.format(dis))
    print('PREÇO = R$0,50 por KM')
    print('Custo da viagem é R${:.2f}'.format(preco))
else:
    preco = dis * 0.45
    print('Sua viagem será de {:.2f}km/h.'.format(dis))
    print('PREÇO = R$0,45 por KM')
    print('Custo da viagem é R${:.2f}'.format(preco))