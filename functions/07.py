# Problem: Write a function that takes variable number of arguments and returns their sum.

result = 0


def sum(*args):
    for i in args:
        global result
        result += i
    return result


print(sum(4, 2, 44, 22, 4, 1, 2, 2))
