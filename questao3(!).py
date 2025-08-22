n = int(input())
a = 0
b = 1
arr = []

for i in range(0, n):
    if i == 0:
        fib = 0
    elif i == 1:
        fib = 1
    else:
        fib = a + b
        a = b
        b = fib
    arr.append(fib)


print(*arr)


