#  Marks report​
marks = [78, 92, 65, 88, 54]

total_marks = sum(marks)
average_marks = total_marks / len(marks)
highest_marks = max(marks)
lowest_marks = min(marks)
# above 70
count = 0
for i in marks:
    if i > 70:
        count += 1

# print
print(total_marks)
print(average_marks)
print(highest_marks)
print(lowest_marks)
print("marks above 70:", count)
