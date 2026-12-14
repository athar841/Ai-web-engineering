students = [
    {"name": "Ali", "marks": [80, 75, 90]},
    {"name": "Sara", "marks": [95, 88, 92]},
    {"name": "Ahmed", "marks": [55, 62, 48]},
]

for student in students:
    name = student["name"]
    marks = student["marks"]

    avg = sum(marks) / len(marks)

    topper = 0
    topper_name = None
    if avg > topper:
        topper_name = name
        topper = avg
        

    status = "Pass" if avg > 60 else "Fail"

    print(f"{name}, {avg:,.2f}, {status}")

print(f"Topper: {name}")
