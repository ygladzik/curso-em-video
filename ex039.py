from datetime import date

print('ALISTAMENTO MILITAR')

nome = str(input('Digite o seu nome: '))
ano = int(input('Digite o ano do seu nascimento: '))

idade = date.today().year - ano
alistamento1 = 18 - idade
alistamento2 = idade - 18

if idade < 18:
    print('Você ainda não pode se alistar a idade mínima é de 18 anos')
    print('Faltam {} anos para você se alistar!'.format(alistamento1))
elif idade > 18:
    print('Você passou do prazo de se alistar! ja faz {} anos'.format(alistamento2))
else:
    print('Você está com 18 anos! Ja está na hora se alistar!')


