print('-' * 30)
print('ANALISE DE PESSOAS')
print('-' * 30)

cont = 0
homens = 0
mulher = 0

while True:
    idade = int(input('Idade: '))
    sexo = str(input('Sexo: [M/F] ')).strip().upper()[0]
    print('-' * 30)
    op = str(input('Quer continuar? [S/N] ')).strip().upper()[0]

    if idade > 18:
        cont += 1

    if sexo == 'M':
        homens += 1
    elif sexo != 'M' and sexo != 'F':
        print('Resposta inválida. Tente novamente.')
        print('-' * 30)

    if sexo == 'F' and idade < 20:
        mulher += 1

    if op == 'N':
        break
    elif op != 'S' and op != 'N':
        print('Resposta inválida. Tente novamente.')
        print('-' * 30)

print(f'\nExistem {cont} pessoas cadastradas com mais de 18 anos.')
print(f'Existem {homens} homens cadastrados.')
print(f'Existem {mulher} mulheres com menos de 20 anos.')