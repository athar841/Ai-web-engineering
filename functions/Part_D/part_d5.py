def order_summary(customer, *items, **extras):
    print(f"Customer: {customer}")
    print(f"Items: {', '.join(items)}")
    for key, val in extras.items():
        print(f"{key} : {val}")


order_summary("Fatima", "Burger", "Fries", delivery="Yes", payment="Cash")
