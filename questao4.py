import sys
input = sys.stdin.read
dados = input().strip().split()

H = int(dados[0])
P = int(dados[1])

media = H / P
print(f"{media:.2f}")


