def triangulo_possivel(a, b, c):
    return (a + b > c) and (a + c > b) and (b + c > a)


import sys
input = sys.stdin.read
dados = input().strip().split()

A = int(dados[0])
B = int(dados[1])
C = int(dados[2])
D = int(dados[3])

if (triangulo_possivel(A, B, C) or triangulo_possivel(A, B, D) or triangulo_possivel(A, C, D) or triangulo_possivel(B, C, D)):
        print('S')
else:
        print('N')


