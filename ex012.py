valor = float(input('Digite o valor da seu produto: R$'))

desconto = valor - (valor * 5 /100)
print('O produto de R${:.2f} , com 5% de desconto custa R${:.2f}'.format(valor, desconto))