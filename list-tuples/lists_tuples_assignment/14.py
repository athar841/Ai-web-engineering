# Task 14 Unpacking
point = (3, 7)
x, y = point
print(x, y)
info = ("Ayesha", 21, "Lahore", "BSCS", 3.6)
name, age, *rest = info
print(name, age, [*rest])
num = (1, 2, 3, 4, 5, 6)
first, *middle, last = num
print(first)
print([*middle])
print(last)
