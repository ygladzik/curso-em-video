import random

a = str(input('Digite o nome do aluno1: '))
b = str(input('Digite o nome do aluno2: '))
c = str(input('Digite o nome do aluno3: '))
d = str(input('Digite o nome do aluno4: '))

apagar = random.choice([a,b,c,d])

print('O aluno sorteado foi {}'.format(apagar))