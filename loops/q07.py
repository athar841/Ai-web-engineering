# Q7. Stock check with tuples

products = [("Laptop", 150000, 3), ("Mouse", 2500, 0),
            ("Keyboard", 5000, 12), ("Monitor", 45000, 2)]

for i in products:
    name = i[0]
    price = i[1]
    stock = i[2]

print(name)