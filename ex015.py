km = float(input('Qual a quantidade de Km rodados: '))
dias = float(input('Quantos dias foi alugado: '))

valor = (km * 0.15) + (dias * 60)

print('Você deve pagar R${:.2f}'.format(valor))