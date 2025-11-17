num = int(input('Digite um número: '))

total = 0

for c in range(1, num + 1):
    if num % c == 0:
        print('\033[32m', end='')
        total += 1
    else:
        print('\033[31m', end='')
    print('{}  '.format(c), end='')
print('\n\033[mO número {} foi divisível {} vezes'.format(num, total))

if total == 2:
    print('É um número primo!')
else:
    print('Ele não é um número primo!')