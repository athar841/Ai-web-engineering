a = int(input("Enter size of one side of triangle: "))
b = int(input("Enter size of second side of triangle: "))
c = int(input("Enter size of third side of triangle: "))

if (a + b <= c) or (a + c <= b) or (c + b <= a):
    print("Not a valid triangle")
elif a == b == c:
    print("(Equilateral) all equal")
elif a == b or b == c or a == c:
    print("(Isosceles) two equal")
else:
    print("Scalene (None equal)")
