# Q3. Highest and lowest price

prices = [450, 1200, 300, 980, 75]

high = prices[0]
low = prices[0]

for item in prices:
    if item > high:
        high = item
    else:
        low = item

print(f"Highest: {high}, Lowest: {low}")
