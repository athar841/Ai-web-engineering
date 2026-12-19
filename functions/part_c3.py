def make_profile(name, age, city="Bahawalpur"):
    message = f"{name}, {age}, {city}"
    return message


print(make_profile("Ali", 21))
print(make_profile(age=19, name="Hira", city="Multan"))
