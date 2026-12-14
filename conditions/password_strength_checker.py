# Password Strength Checker
# Problem: Check if a password is "Weak", "Medium", or "Strong". Criteria: < 6 chars (Weak), 6-10 chars (Medium), >10 chars (Strong).

password = input("Enter a password: ").strip()

password_length = len(password)

if password_length < 6:
    print("weak password")
elif password_length <= 10:
    print("Medium password")
else:
    print("strong password")
