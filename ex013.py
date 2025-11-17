salario = float(input('Qual é o seu salario? R$'))

aumento = salario + (salario * 15 / 100)
print('O seu salário base é R${:.2f}, com 15% de aumento você passa a receber R${:.2f}'.format(salario, aumento))