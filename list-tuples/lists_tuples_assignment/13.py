# Task 13 Update a price tuple
prices = (250, 400, 150)

# prices[0] = 30 # TypeError: 'tuple' object does not support item assignment
print("TypeError: 'tuple' object does not support item assignment")

list_prices = list(prices)
list_prices[0] = 300
prices = tuple(list_prices)
print(prices)
list_prices = list(prices)
list_prices.append(500)
prices = tuple(list_prices)
print(prices)
list_prices = list(prices)
list_prices.remove(400)
prices = tuple(list_prices)
print(prices)
