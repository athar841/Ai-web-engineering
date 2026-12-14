balance = 10000
history = []

while True:
    print("\n1. Deposit Balance")
    print("2. Withdraw Balance")
    print("3. Check Balance")
    print("4. Exit\n")

    choice = input("Enter a number between (1-4): ")

    if choice == "1":
        amount = float(input("Enter deposit amount: "))

        if amount > 0:
            balance += amount
            history.append(("Deposit", amount, balance))
            print(f"Deposited Amount: {amount:,.2f}")
            print(f"Current Balance: {balance:,.2f}")
        else:
            print("Amount must be positive.")

    elif choice == "2":
        amount = float(input("Enter withdrawal amount: "))

        if 0 < amount <= balance:
            balance -= amount
            history.append(("Withdrawal", amount, balance))
            print(f"Withdrawn Amount: {amount:,.2f}")
            print(f"Remaining Balance: {balance:,.2f}")
        else:
            print("Invalid amount")

    elif choice == "3":
        print(f"Current Balance: {balance:,.2f}")

    elif choice == "4":
        print("Thanks!")
        break

    else:
        print("Please enter a correct choice (1-4).")
