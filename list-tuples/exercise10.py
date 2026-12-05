#  List of tuples​

students = [("Ali", 85), ("Sara", 92), ("Ahmed", 76), ("Hina", 64)]

for name, num in students:
    print(f"{name} scored {num}. ")

# topper
topper = max(students)
print(topper)

# passed student( marks 70 or above)
names = []
for name, num in students:
    if num >= 70:
        names.append(name)
print(names)
