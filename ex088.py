from random import sample

qtd_jogos = int(input('Quantos jogos você quer gerar? '))
jogos = []

for i in range(qtd_jogos):
    palpite = sorted(sample(range(1, 61), 6))
    jogos.append(palpite)

print('\n' + '='*40)
print(f'{"MEGA SENA - PALPITES":^40}')
print('='*40)

for i, jogo in enumerate(jogos, 1):
    print(f'Jogo {i}: {jogo}')

print('='*40)