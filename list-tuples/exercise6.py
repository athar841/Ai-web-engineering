# Rotate a list​
r = [1, 2, 3, 4, 5]

first_two_items = r[:2]
last_three_items = r[2:]

rotate_r = last_three_items + first_two_items
# print
print(rotate_r)
