def is_palindrome(word):
    return bool(word.lower() == word[::-1].lower())


print(is_palindrome("Madam"), is_palindrome("Lahore"))
