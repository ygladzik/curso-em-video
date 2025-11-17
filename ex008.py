metros = float(input('Digite o valor em metros: '))

cent = metros * 100
mil = metros * 1000

print('Seu valor em metros é: {}m'.format(metros))
print('Seu valor em centímetros é: {:.0f}cm'.format(cent))
print('Seu avlor em milímetros é: {:.0f}mm'.format(mil))