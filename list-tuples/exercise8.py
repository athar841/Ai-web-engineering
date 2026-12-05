# Student record​
student = ("BSIT-12", "Sara", 88)
# unpacking
roll_no = student[0]
name = student[1]
marks = student[2]

# student[2] = 95
#     ~~~~~~~^^^
# TypeError: 'tuple' object does not support item assignment

# tuples to list
student = list(student)

student[2] = 95

# list to tuples

student = tuple(student)

# print
print(student)
