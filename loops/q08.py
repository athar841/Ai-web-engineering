# Q8. Unique values and the most frequent

nums = [3, 5, 3, 8, 5, 3, 9]
counts = {}

for num in nums:
    if num in counts:
        counts[num] += 1
    else:
        counts[num] = 1

set_nums = set(nums)

print(f"Unique: {set_nums}")
print(f"Most frequent: {counts[3]}")
