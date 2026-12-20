def min_max(numbers):
    sorted_num = sorted(numbers)
    return sorted_num[0], sorted_num[-1]


lowest, highest = min_max([45, 12, 78, 3, 56])
print(lowest, highest)