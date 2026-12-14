# Q4. Even multiples of 7

tab_num = 7
result = 0

for i in range(1, 10 + 1):
    result = tab_num * i

    if result % 2 == 0:
        print(result)
