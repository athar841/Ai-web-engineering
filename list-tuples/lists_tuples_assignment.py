# Task 01 Fruit market
fruits = ["mango", "guava", "banana", "apple", "orange", "grapes", "peach"]

print(type(fruits))
print(len(fruits))
print(fruits[0])
print(fruits[-2])
print(fruits[2:5])
print(fruits[:3])
print(fruits[4:])
print(fruits[-3:-1])

# Task 02 Mixed data types
student = ["Hamza", 20, True, 3.45]
print(student)
print(type(student[0]), type(student[1]), type(student[2]), type(student[3]))
cities = ("Lahore", "Multan", "Quetta")
list_cities = list(cities)
print(list_cities)
print(type(list_cities))

# Task 03 Is it in the list?
print("Multan" in cities)
print("Sialkot" in cities)
print("Sialkot" not in cities)

# Task 04 Change the colours
colors = ["red", "green", "blue", "yellow", "black"]
colors[1] = "White"
print(colors)
colors[2:4] = ["pink", "purple"]
print(colors)
colors[1:2] = ["gold", "sliver"]
print(colors)
colors[0:3] = ["orange"]
print(colors)

# Task 05 Build a timetable
subjects = ["English", "Maths"]
subjects.append("Physics")
print(subjects)
subjects.insert(1, "Urdu")
print(subjects)
subjects.extend(("Chemistry", "Biology"))
print(subjects)
subjects.extend(["Computer"])
print(subjects, len(subjects))

# Task 06 Empty the pencil box
items = ["pen", "pencil", "eraser", "pen", "ruler", "sharpener"]
items.remove("pen")  # first occurrence will be removed.
print(items)
items.pop(2)
print(items)
items.pop()
print(items)
del items[0]
print(items)
items.clear()
print(items)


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

# Task 08 Result card
grades = ["A", "B", "A", "C", "B", "A", "D"]
count_A = grades.count("A")
count_B = grades.count("B")
count_C = grades.count("C")
print(count_A, count_B, count_C)

index_C = grades.index("C")
index_B = grades.index("B")

print(index_C, index_B)

# Task 09 Three ways to copy
original = [10, 20, 30]
ref = original
c1 = original.copy()
c2 = list(original)
c3 = original[:]
original.append(40)
ref[0] = 99

print(original)
print(
    ref
)  # This changed because it directly reference to same in memory object like original.
print(c1)
print(c2)
print(c3)

# Task 10 Join two lists
a = [1, 2, 3]
b = [4, 5]
c = a + b  # it just simply concatenate two list
print(c, a)
a.extend(b)  # used for add multiple item in list to existing list
print(a)

# Task 11 Days of the week
days = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
print(len(days), type(days))
print(days[0], days[-1])
print(days[1:-2])
print(days[-2:])
print(days[:3])
print("Sat" in days)
print("holiday" in days)