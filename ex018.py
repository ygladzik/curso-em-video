import math

ang = float(input('Digite o ângulo que vc deseja calcular: '))

tan = math.tan(math.radians(ang))
sin = math.sin(math.radians(ang))
cos = math.cos(math.radians(ang))

print('Seu ângulo é {}'.format(ang))
print('A tangente é {}'.format(tan))
print('O seno é {}'.format(sin))
print('O cosseno é {}'.format(cos))