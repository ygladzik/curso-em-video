print('APROVAÇÃO DE EMPRÉSTIMO')

casa = float(input('Digite o valor da casa: '))
salario = float(input('Digite o salário do comprador: '))
anos = int(input('Digite em quantos anos deseja pagar: '))

prestacao = casa / (anos * 12)
minimo = salario * 0.30

if prestacao >= minimo:
    print('Para comprar a casa de R${:.2f} em {} anos, a prestação será de R${:.2f}'.format(casa, anos, prestacao))
    print('Empréstimo não foi aprovado!')
    print('Excede 30% do seu salário de R${}'.format(salario))
else:
    print('Para comprar a casa de R${:.2f} em {} anos, a prestação será de R${:.2f}'.format(casa, anos, prestacao))
    print('Empréstimo foi aprovado!')
