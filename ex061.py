print('PROGRESSÃO ARITMÉTICA')

print('\n10 TERMOS DE UMA PA')

primeiro = int(input('Digite o valor do  primeiro termo: '))
razao = int(input('Qual a razão: '))
termo = primeiro
cont = 1
total = 0
mais = 10

while mais != 0:
    total += mais
    while cont <= total:
        print('{} -> '.format(termo), end='')
        termo += razao
        cont += 1
    print('PAUSA')
    mais = int(input('Quantos termos você quer mostrar a mais: '))
print('FIM')
print('\nTotal de termos: {}'.format(total))