def digit_sum(n):
    str_n = str(n)
    sum = 0
    for i in str_n:
        sum += int(i)

    return sum


print(digit_sum(4567))
