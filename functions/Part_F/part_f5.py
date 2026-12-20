def power(base, exp):
    if exp < 1:
        return 1
    else:
        return base * power(base, exp - 1)


print(power(3, 4))
