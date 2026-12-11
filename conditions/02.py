person_age = int(input("Enter age: "))
if person_age >= 18:
    print("Eligible to vote")
else:
    print(f"Not eligible, wait {18 - person_age} more years")
