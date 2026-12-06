# Task 07 Sorting
numbers = [42, 7, 19, 88, 3, 56]
numbers.sort()
print(numbers)
numbers.sort(reverse=True)
print(numbers)

names = ["zara", "Ali", "bilal", "Hina"]
names.sort()
print(
    names
)  # Output:['Ali', 'Hina', 'bilal', 'zara'], sort() methods arrange or sort using ASCII characters where capital letter come first
names.sort(key=str.lower)
print(names)
names.reverse()
print(names)
