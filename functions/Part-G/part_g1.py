def sum(a, b):
    return a + b


def difference(a, b):
    return a - b


def multiply(a, b):
    return a * b


def division(a, b):
    if b == 0:
        return "Cannot divide by zero"
    else:
        return a / b


def calculator(a, b, op):
    if op == "+":
        return sum(a, b)
    elif op == "-":
        return difference(a, b)
    elif op == "*":
        return multiply(a, b)
    elif op == "/":
        return division(a, b)
    else:
        return "Unknown operation"


print(
    calculator(10, 5, "+"),
    calculator(10, 5, "/"),
    calculator(10, 0, "/"),
    calculator(10, 5, "%"),
)
