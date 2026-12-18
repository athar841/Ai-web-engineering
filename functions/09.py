def gen_even(limit):
    num = 0
    while num <= limit:
        if num % 2 == 0:
            yield num
        num += 1


for even_num in gen_even(44):
    print(even_num)
