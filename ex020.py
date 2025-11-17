import random

a = str(input('Digite o nome do aluno1: '))
b = str(input('Digite o nome do aluno2: '))
c = str(input('Digite o nome do aluno3: '))
d = str(input('Digite o nome do aluno4: '))

ordem = [a, b, c, d]
random.shuffle(ordem)

print('A ordem dos alunos é {}'.format(ordem))