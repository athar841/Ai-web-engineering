# Task 18 tuple inside a tuple
record = ("BSCS-07", "Bilal", (78, 85, 90))
roll, name, marks = record
list_marks = list(marks)
list_marks.append(88)
sorted(list_marks)

print(roll, name, list_marks, max(list_marks), len(list_marks))
