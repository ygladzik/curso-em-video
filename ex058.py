import random

numero = random.randint(0,10)

print('Descubra o número entre 0 e 10')
acertou = False
palpites = 0

while not acertou:
    n = int(input('Digite um número: '))
    palpites += 1
    if n == numero:
        acertou = True
    if n < numero:
        acertou = False
        print('Mais... Tente novamente.')
    elif n > numero:
        acertou = False
        print('Menos... Tente novamente.')

print('Acertou em {} palpites.'.format(palpites))
