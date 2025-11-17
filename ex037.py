import os

print('CONVERSOR DE BASES NUMÉRICAS!')

num = int(input('Digite um número inteiro:'))

print('CONVERSOR DE BASES NUMÉRICAS!\n')

print('Seu número é {} \n'.format(num))

print('ESCOLHA A OPÇÃO QUE DESEJA CONVERTER')
print('[1] - Converter para BINARIO')
print('[2] - Converter para OCTAL')
print('[3] - Converter para HEXADECIMAL\n')

valor = int(input('Digite: \n\n'))

if valor == 1:
    print('Converter para BINARIO')
    print('O número {} convertido para binário é igual a {}'.format(num, bin(num)[2:]))
elif valor == 2:
    print('Converter para OCTAL')
    print('O número {} convertido para octal é igual a {}'.format(num, oct(num)[2:]))
elif valor == 3:
    print('Converter para HEXADECIMAL')
    print('O número {} convertido para hexadecimal é igual a {}'.format(num, hex(num)[2:]))
else:
    print('Opção inválida')
