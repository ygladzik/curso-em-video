sal = float(input('Qual o seu salário: '))

if sal >= 1250:
    aumento = (sal * 0.10) + sal
    print('O seu salário de R${:.2f}, teve um aumento de 10%, ficando R${:.2f}'.format(sal, aumento))
else:
    aumento = (sal * 0.15) + sal
    print('O seu salário de R${:.2f}, teve um aumento de 15%, ficando R${:.2f}'.format(sal, aumento))