# Problem: Create a function that returns both the area and circumference of a circle given its radius.
import math

PI = math.pi


def main():
    circle_area, circle_circumference = area_circumference(10)
    print(f"Area of circle: {circle_area:,.2f}")
    print(f"circumference of a circle: {circle_circumference:,.2f}")


def area_circumference(radius):
    area = PI * (radius**2)
    circumference = 2 * PI * radius
    return area, circumference


main()
