# ex089.py - Boletim com lista composta

ficha = []

while True:
    nome = input("Nome: ").strip()
    try:
        n1 = float(input("Nota 1: "))
        n2 = float(input("Nota 2: "))
    except ValueError:
        print("Entrada inválida. Use números para as notas.")
        continue
    media = (n1 + n2) / 2
    ficha.append([nome, [n1, n2], media])

    resp = input("Quer continuar? [S/N] ").strip().upper()
    if resp and resp[0] == 'N':
        break

print("-" * 40)
print(f"{'No.':<4}{'NOME':<20}{'MÉDIA':>8}")
print("-" * 40)
for i, aluno in enumerate(ficha):
    print(f"{i:<4}{aluno[0]:<20}{aluno[2]:>8.1f}")
print("-" * 40)

while True:
    try:
        opc = int(input("Mostrar notas de qual aluno? (999 interrompe) "))
    except ValueError:
        print("Digite um número válido.")
        continue
    if opc == 999:
        break
    if 0 <= opc < len(ficha):
        aluno = ficha[opc]
        print(f"Notas de {aluno[0]} são {aluno[1]}")
    else:
        print("Aluno inválido. Tente novamente.")

print("Programa finalizado.")