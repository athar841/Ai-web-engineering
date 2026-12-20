def print_details(**info):
    for key, val in info.items():
        print(f"{key}: {val}")


print_details(name="Ahmed", age=22, city="Karachi")
