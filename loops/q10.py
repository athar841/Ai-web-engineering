cart = {}

while True:
    print("\n1. Add item")
    print("2. View cart")
    print("3. Checkout")

    choice = input("\nEnter your choice (1-3): ")

    if choice == "1":
        name = input("Enter item name: ")
        price = float(input("Enter item price: "))
        qty = int(input("Enter quantity: "))

        if price > 0 and qty > 0:
            cart[name] = {"price": price, "qty": qty}
            print("Item added.")
        else:
            print("Price and quantity must be positive.")

    elif choice == "2":
        total = 0

        print("\n================ YOUR CART =====================")
        print(f"{'Item':18}{'Qty':>5}{'Price':>11}{'Total':>14}")
        print("-" * 48)

        for name in cart:
            price = cart[name]["price"]
            qty = cart[name]["qty"]
            amount = price * qty
            total += amount

            print(f"{name:18}{qty:>5}{price:>11.2f}{amount:>14.2f}")

        print("-" * 48)
        print(f"Total: Rs {total:.2f}")
        print("=" * 48)

    elif choice == "3":
        total = 0

        print("\n============== CHECKOUT RECEIPT ================")
        print(f"{'Item':18}{'Qty':>5}{'Price':>11}{'Total':>14}")
        print("-" * 48)

        for name in cart:
            price = cart[name]["price"]
            qty = cart[name]["qty"]
            amount = price * qty
            total += amount

            print(f"{name:18}{qty:>5}{price:>11.2f}{amount:>14.2f}")

        print("-" * 48)
        print(f"Total: Rs {total:.2f}")

        if total > 5000:
            discount = total * 0.10
            total -= discount
            print(f"Discount: Rs {discount:.2f}")

        print(f"Amount: Rs {total:.2f}")
        print("=" * 48)
        print("        Thank you for shopping!")
        break

    else:
        print("Please enter a valid choice (1-3).")