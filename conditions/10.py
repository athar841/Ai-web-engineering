mobile_balance = int(input("Enter your mobile balance: "))
package_price = int(input("Price of package: "))

if mobile_balance > package_price:
    print(f"Package activated, Remaining Balance: {mobile_balance - package_price}")
elif package_price < mobile_balance:
    print(f"Insufficient balance, need Rs {package_price - mobile_balance} more")
else:
    print(f"Package activated, Remaining Balance: {mobile_balance - package_price} ")
