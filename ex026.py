frase = str(input('Digite uma frase: ')).upper()

print('A frase tem {} letras a'.format(frase.count('A')))
print('A primeira letra A aparece na posição {}'.format(frase.find('A')+1))
print('A ultima letra A apaerece na posição {}'.format(frase.rfind('A')+1))
