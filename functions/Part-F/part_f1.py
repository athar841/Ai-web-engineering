def countdown(n):

    if n >= 1:
        print(n)
        countdown(n - 1)
    else:
        print("Go!")


countdown(3)
