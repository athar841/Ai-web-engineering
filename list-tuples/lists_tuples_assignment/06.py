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
