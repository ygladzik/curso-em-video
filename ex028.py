import random

numero = random.randint(0,5)

print('Descubra o número entre 0 e 5')
n = int(input('Qual o número correto: '))

if n == numero:
    print('Você acertou! o número sorteado foi {}'.format(numero))
else:
    print('Você perdeu, seu número é {}, e o número sorteado foi {}'.format(n, numero))