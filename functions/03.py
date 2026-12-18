# Problem: Write a function multiply that multiplies two numbers, but can also accept and multiply strings.


def multiple_2(a, b):
    if (
        isinstance(a, (int, float))
        and isinstance(b, (int, float))
        or (isinstance(a, str) and isinstance(b, int))
        or (isinstance(a, int) and isinstance(b, str))
    ):
        return a * b
    else:
        return "Cannot multiply these inputs (e.g., two strings or a string with a decimal)"


result = multiple_2(21, 32)
print(f"Result: {result}")
