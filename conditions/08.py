char = input("Enter one character: ").lower().strip()

if char.isdigit():
    print("Digit")
elif char.isalpha():
    if char in "aeiou":
        print("Vowel")
    else:
        print("Consonant")
else:
    print("Special character")
