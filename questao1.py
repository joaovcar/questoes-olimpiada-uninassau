
teste = 1
while True:
        V = int(input())

        if V == 0:
            break

        notas_50 = V // 50
        V %= 50

        notas_10 = V // 10
        V %= 10

        notas_5 = V // 5
        V %= 5

        notas_1 = V

        print(f"Teste {teste}")
        print(f"{notas_50} {notas_10} {notas_5} {notas_1}")
        print()

        teste += 1



