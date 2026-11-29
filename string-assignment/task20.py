email = " Hamza.Ali@Gmail.com "
# clean and email and print it
clean = email.strip().lower()
print(clean)
# check it contains "@"
print("@" in clean)
# check whether it end with ".com"
print(clean.endswith(".com"))
# check the index of "@"
at = clean.index("@")
print(at)
# slice the clean email till at
user_name = clean[:at]
print(user_name)
# username using f-string
print(f"Username: {user_name}")
