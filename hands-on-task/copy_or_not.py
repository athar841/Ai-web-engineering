# Copy or not?​
a = [1, 2, 3]
b = a
c = a.copy()

a.append(4)

print(a)
print(b)
print(
    c
)  # Output: [1, 2, 3], because the methods .copy() create shallow copy, stored in another address in memory rather than referring to same memory object.
