
import sys
input = sys.stdin.read
dados = input().strip().split()

N = int(dados[0])
fila_inicio = list(map(int, dados[1:N + 1]))
M = int(dados[N + 1])
remove_fila = set(map(int, dados[N + 2:N + 2 + M]))

fila_fim = [pessoa for pessoa in fila_inicio if pessoa not in remove_fila]

print(" ".join(map(str, fila_fim)))



