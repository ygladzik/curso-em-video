from datetime import date

print('CLASSIFICANDO ATLETAS')

ano = int (input('Digite seu ano de nascimento do atleta: '))

idade = date.today().year - ano

if idade <= 9:
    print('Você tem {} anos'.format(idade))
    print('Atleta MIRIM')
elif idade <= 14:
    print('Você tem {} anos'.format(idade))
    print('Atleta INFANTIL')
elif idade <= 19:
    print('Você tem {} anos'.format(idade))
    print('Atleta JÚNIOR')
elif idade <= 25:
    print('Você tem {} anos'.format(idade))
    print('Atleta SÊNIOR')
else:
    print('Você tem {} anos'.format(idade))
    print('Atleta MASTER')