while True:
    password = input("Enter a password: ").strip()

    is_digit = False
    is_upper = False

    for i in password:
        if i.isdigit():
            is_digit = True
        if i.isupper():
            is_upper = True

    if len(password) < 8:
        print("Weak")
    elif not is_digit or not is_upper:
        print("weak too short")
    else:
        print("password accepted")
        break
