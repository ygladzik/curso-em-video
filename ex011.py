largura = float(input('Digite a largura: '))
altura = float(input('Digite a altura: '))

area = largura * altura
tinta = area / 2

print('A largura da sua parede é: {:.2f}m'.format(largura))
print('A altura da sua parede é: {:.2f}m'.format(altura))
print('A área da sua parede é: {:.2f}m'.format(area))
print('Você precisa de {:.2f}l de tinta para pintar a sua parede.'.format(tinta))