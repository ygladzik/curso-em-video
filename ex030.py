print('---DESCUBRA SE O NÚMERO É PAR OU ÍMPAR---')

num = int(input('Digite um número:'))
resultado = num % 2
if resultado == 0:
    print('O número {} é Par'.format(num))
else:
    print('O número {} é Impar'.format(num))