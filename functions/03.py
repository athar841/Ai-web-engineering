# Problem: Write a function multiply that multiplies two numbers, but can also accept and multiply strings.


def multiple_2(a, b):
    if (
        isinstance(a, (int))
        and isinstance(b, (int))
        or (isinstance(a, str) and isinstance(b, int))
        or (isinstance(a, int) and isinstance(b, str))
    ):
        return a * b
    else:
        return "cannot multiply these input"


result = multiple_2(21, 32)
print(f"Result: {result}")
