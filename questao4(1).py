
n = int(input())


resultados = []

r
for _ in range(n):
    nome = input()
    dificuldade = float(input())
    notas = list(map(float, input().split()))  

    
    notas.remove(max(notas))
    notas.remove(min(notas))

    
    soma_notas = sum(notas)

   
    resultado = soma_notas * dificuldade


    resultados.append(f"{nome} {resultado:.2f}")


for resultado in resultados:
    print(resultado)
