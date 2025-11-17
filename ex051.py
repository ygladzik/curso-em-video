print('PROGRESSÃO ARITMÉTICA')

print('\n\n10 TERMOS DE UMA PA')

termo = int(input('Digite o valor do  primeiro termo: '))
razao = int(input('Qual a razão: '))
decimo = termo + (10 - 1) * razao

for c in range(termo, decimo + razao, razao):
    print('{}  '.format(c), end='- ')
print('FIM')


