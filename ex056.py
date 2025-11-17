print('ANALISADOR COMPLETO')

soma = 0
media = 0
maior = 0
nomevelho = ''
menor = 0

for pessoa in range (1, 5):
    nome = str(input('Digite o nome da {}° pessoa: '.format(pessoa)))
    idade = int(input('Digite a idade da {}° pessoa: '.format(pessoa)))
    sexo = str(input('Digite o sexo da {}° pessoa: '.format(pessoa)))
    print('++++++++++++++++++++++++++++++++++')
    soma += idade

    if pessoa == 1 and sexo in 'Mm':
        maior = idade
        nomevelho = nome
    if sexo in 'Mm' and idade > maior:
        maior = idade
        nomevelho = nome
    if sexo in 'Ff' and idade < 20:
        menor += 1


media = soma / 4

print('A média de idade do grupo é de {} anos'.format(media))
print('O nome do Homem mais velho é {}, ele tem {} anos'.format(nomevelho, maior))
print('Existem {} mulheres com menos de 20 anos'.format(menor))