matric_marks = int(input("Matric marks in percentage %: "))
inter_marks = int(input("Inter marks in percentage %: "))
entry_test_marks = int(input("Entry Test marks in percentage %: "))

if (matric_marks >= 60 and inter_marks >= 50) or entry_test_marks >= 70:
    print("Eligible")
else:
    print("Not Eligible")
