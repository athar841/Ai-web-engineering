def check_password(p):
    if len(p) < 8:
        return "Weak: too short"

    is_digit = False
    is_capital = False

    for char in p:
        if char.isdigit():
            is_digit = True

        if char.isupper():
            is_capital = True

    if not is_digit:
        return "Weak: add a number"

    if not is_capital:
        return "Weak: add a capital letter"

    return "Strong"


print(check_password("abc"))
print(check_password("abcdefgh"))
print(check_password("abcdefg1"))
print(check_password("Rohi2026x"))
