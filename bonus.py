import math

# Bonus: find the error

# int("3.5")

"""Traceback (most recent call last):
   line 2, in <module>
    int("3.5")
    ~~~^^^^^^^
# ValueError: invalid literal for int() with base 10: '3.5' """

# fix, after changing from int("3.5") -> float("3.5")
x = float("3.5")

print(math.trunc(x))
