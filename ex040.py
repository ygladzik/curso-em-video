print('MÉDIA DE NOTAS\n')

nota1 = float(input('Digite a primeira nota: '))
nota2 = float(input('Digite a segunda nota: '))

media = (nota1 + nota2) / 2

if media >= 7:
    print('\nSua média é de {:.1f}, você foi aprovado.'.format(media))
elif media >= 5:
    print('\nSua média é de {:.1f}, você está em recuperação.'.format(media))
else:
    print('\nSua média é de {:.1f}, você foi reprovaodo'.format(media))