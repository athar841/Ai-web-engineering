# Problem: Create a recursive function to calculate the factorial of a number.


def calculate_factorial(n):
    if n <= 1:
        return "can not possible to calculate factorial of number less 1"
    elif n == 0 or n == 1:
        return 1
    else:
        return n * calculate_factorial(n - 1)


factorial = calculate_factorial(-1)

print(f"Factorial: {factorial}")
