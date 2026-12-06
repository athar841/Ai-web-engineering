# Task 16 Kiryana stock
stock = ["rice", "sugar", "flour"]
rates = (180, 160, 120)
stock.append("oil")
list_rates = list(rates)
list_rates.append(500)
rates = tuple(list_rates)
print(stock, rates, len(stock) == len(rates))
sorted_rates = sorted(rates)
print(sorted_rates[-1], sorted_rates[0])
print(sorted(stock), stock)
