numeros = []

cont = 0

while True:
    n = int(input('Digite um valor: '))
    if n not in numeros:
        numeros.append(n)
        print('Valor adicionado com sucesso...')
        cont += 1
    else:
        print('Valor duplicado! Digite novamente')
    r = str(input('Quer continuar? [S/N] '))
    if r in 'Nn':
        break

print('-=' * 30)
numeros.sort(reverse=True)
print(f'Foram digitados {cont} números!')
print(f'A lista em ordem decrescente foi {numeros}')
if 5 in numeros:
    print('O número 5 está na lista')
else:
    print('O número 5 não está na lista')