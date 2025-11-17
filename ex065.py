print('MAIOR E MENOR')

n = 0
maior = 0
menor = 0
media = 0
soma = 0
quant = 0

cont = 'S'

while cont in 'Ss':
    n = int(input('Digite um número: '))
    soma += n
    quant += 1
    if quant == 1:
        maior = menor = n
    else:
        if n > maior:
            maior = n
        if n < menor:
            menor = n
    cont = str(input('Quer continuar? [S/N] ')).upper().strip()[0]
media = soma / quant
print('Você digitou {} número e a média foi {}'.format(quant, media))
print('O maior número foi {} e o menor foi {}'.format(maior, menor))