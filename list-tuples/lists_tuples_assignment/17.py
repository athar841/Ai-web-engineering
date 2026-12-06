# Task 17 Swap the ends
nums = [10, 20, 30, 40, 50]
first, *middle, last = nums
swapped_list = [last] + middle + [first]
print(swapped_list)
