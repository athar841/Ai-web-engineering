# Problem: Create a recursive function to calculate the factorial of a number.


def calculate_factorial(n):
    if n <= 0:
        return "factorial requires a positive integer"
    elif n == 0 or n == 1:
        return 1
    else:
        return n * calculate_factorial(n - 1)


factorial = calculate_factorial(5)
print(f"Factorial: {factorial}")
