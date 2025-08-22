import sys
input = sys.stdin.read
dados = input().splitlines()

teste = 1
index = 0

while index < len(dados):
        N = int(dados[index])
        if N == 0:
            break

        nome1 = dados[index + 1]
        nome2 = dados[index + 2]
        index += 3

        resultado = []
        for _ in range(N):
            A, B = map(int, dados[index].split())
            index += 1
            if (A + B) % 2 == 0:
                resultado.append(nome1)
            else:
                resultado.append(nome2)

        print(f"Teste {teste}")
        for result in resultado:
            print(result)
        print()

        teste += 1
     
    
