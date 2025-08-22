teste = 1

while True:
        N = int(input())

        if N == 0:
            break

        tickets = list(map(int, input().split()))

        vencedor = -1

        for i in range(N):
            if tickets[i] == (i + 1):
                vencedor = tickets[i]
                break

        print(f"Teste {teste}")
        print(vencedor)
        print()

        teste += 1


