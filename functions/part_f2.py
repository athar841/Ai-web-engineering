def factorial(n):
    if n < 0:
        return "factorial require positive integer"
    elif n <= 1:
        return 1
    else:
        return n * factorial(n - 1)


print(factorial(5))
