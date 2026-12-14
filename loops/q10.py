cart = {}

while True:
    print("\n1. Add item")
    print("2. View cart")
    print("3. Checkout")

    choice = input("\nEnter your choice(1-3): ")

    if choice == "1":
        name = input("Enter item name: ")
        price = float(input("Enter item price: "))

        if price > 0:
            cart[name] = price
            print("Item added .")
        else:
            print("Price must be positive.")

    elif choice == "2":
        total = 0

        for name in cart:
            print(f"{name}: Rs {cart[name]:.2f}")
            total += cart[name]

        print(f"Total: Rs {total:.2f}")

    elif choice == "3":
        total = 0

        for name in cart:
            total += cart[name]

        print(f"Total: Rs {total:.2f}")

        if total > 5000:
            discount = total * 0.10
            total -= discount
            print(f"Discount: Rs {discount:.2f}")

        print(f"Amount: Rs {total:.2f}")
        break

    else:
        print("Please enter a valid choice(1-3).")
