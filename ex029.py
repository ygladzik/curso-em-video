print('RADAR ELETRÔNICO')

velocidade = float(input('Qual a velocidade do carro: '))

if velocidade > 80:
    print('Você foi multado por excesso de velocidade, sua velocidade é {}km/h'.format(velocidade))
    multa = (velocidade - 80) * 7
    print('Sua multa é de R${:.2f}'.format(multa))
else:
    print('Você está dentro do limite de velocidade, sua velocidade é {}km/h'.format(velocidade))





