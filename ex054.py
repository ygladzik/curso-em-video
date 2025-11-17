from datetime import date

print('GRUPO DA MAIORIDADE')


atual = date.today().year
maior = 0
menor = 0

for pessoa in range(1, 8):
    nasc = int(input('Em que ano a {}° pessoa nasceu:'.format(pessoa)))
    idade = atual - nasc

    if idade >= 21:
        maior += 1
    else:
        menor += 1

print('\n{} Pessoas atingiram a maioridade'.format(maior))
print('{} Pessoa não atingiram a maioridade'.format(menor))