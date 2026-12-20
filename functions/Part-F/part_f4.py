def fib(n):
    a = 0
    b = 1

    for i in range(n):
        sum = a + b
        a = b
        b = sum

    return a


print([fib(i) for i in range(10)])
