def total_bill(prices):
    sum = 0
    for i in prices:
        sum += i
    return sum


print(total_bill([250, 120, 80, 550]))
