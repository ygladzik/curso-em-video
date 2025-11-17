print('Maior e Menor da Sequência')

maior = 0
menor = 0

for pessoa in range (1, 6):
    peso = float(input('Qual o peso da {}° pessoa: '.format(pessoa)))
    if pessoa == 1:
        maior = peso
        menor = peso
    else:
        if peso > maior:
            maior = peso
        if peso < menor:
            menor = peso
print('O maior peso é {:.2f}kg'.format(maior))
print('O menor peso é {:.2f}kg'.format(menor))