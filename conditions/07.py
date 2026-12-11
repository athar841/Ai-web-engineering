bill_amount = int(input("Enter a bill amount: "))
discount_percentage = None

if bill_amount >= 5000:
    discount_percentage = 10
elif 2000 <= bill_amount <= 4999:
    discount_percentage = 5
else:
    discount_percentage = 0

discount_amount = bill_amount * (discount_percentage / 100)
final_pay_amount = bill_amount - discount_amount

print(f"Discount: {discount_amount}, Pay: {final_pay_amount}")
