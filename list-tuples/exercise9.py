#  Vote counter​

votes = ("A", "B", "A", "C", "A", "B")
votes_count_a = votes.count("A")
votes_count_b = votes.count("B")
votes_count_c = votes.count("C")
index_c = votes.index("C")

# print
print(f"A = {votes_count_a}")
print(f"B = {votes_count_b}")
print(f"C = {votes_count_c}")
print(f"first C at index {index_c}")
