print('VALIDAÇÃO DE DADOS')

s = str(input('Qual seu sexo (M/F): ')).upper().strip()[0]

while s not in 'MmfF':
    print('\nDigite novamente.')
    s = str(input('Qual seu sexo (M/F): ')).upper().strip()[0]
print('Sexo {} resgistrado com sucesso.'.format(s))
