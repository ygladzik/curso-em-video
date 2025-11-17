print('ÍNDICE DE MASSA CORPORAL')

altura = float(input('Digite sua altura: '))
peso = float(input('Digite seu peso: '))

imc = peso / (altura * altura)

if imc < 18.5:
    print('Seu IMC é {:.2f}'.format(imc))
    print('ABAIXO DO PESO')
elif imc < 25:
    print('Seu IMC é {:.2f}'.format(imc))
    print('PESO IDEAL')
elif imc < 30:
    print('Seu IMC é {:.2f}'.format(imc))
    print('SOBREPESO')
elif imc < 40:
    print('Seu IMC é {:.2f}'.format(imc))
    print('OBESIDADE')
else:
    print('Seu IMC é {:.2f}'.format(imc))
    print('OBESIDADE MÓRBIDA')