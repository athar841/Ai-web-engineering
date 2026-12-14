# Q5. Grade report from a dictionary

students = {"Ali": 85, "Sara": 92, "Ahmed": 76, "Hina": 58, "Bilal": 64}

sum = 0

for key, val in students.items():
    if val >= 80:
        print(f"{key} A")
    elif 70 <= val <= 79:
        print(f"{key} B")
    elif 60 <= val <= 69:
        print(f"{key} C")
    else:
        print(f"{key} F")

    sum += val
    avg = sum / len(students)

print(f"Average: {avg}")
