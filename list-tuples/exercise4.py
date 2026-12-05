#  Remove duplicates​
nums = [3, 1, 3, 2, 1, 5]

new_nums = []

for items in nums:
    if items not in new_nums:
        new_nums.append(items)

print(new_nums)
