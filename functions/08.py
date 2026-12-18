# Problem: Create a function that accepts any number of keyword arguments and prints them in the format key: value.


def key_value(**kwargs):
    for key, val in kwargs.items():
        print(f"{key} = {val}")


key_value(name="athar", course="Ai web engineer", reg="123")
