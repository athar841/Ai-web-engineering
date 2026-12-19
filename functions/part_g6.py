def atm(balance, amount):
    if amount <= 0:
        return "Invalid withdrawal amount.", balance
    elif amount > balance:
        return "Insufficient balance", balance
    elif amount % 500 != 0:
        return "Enter a multiple of 500", balance
    else:
        return "Please collect your cash", balance - amount


print(atm(10000, 3500))
print(atm(10000, 2300))
print(atm(2000, 5000))
