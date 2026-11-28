price = "1250.50"
qty = "3"

# converting data type
price = float(price)
qty = int(qty)

# calculation
sub_total = price * qty
service_charge = sub_total * (10 / 100)
total = sub_total + service_charge

# print

print(f"Subtotal: {sub_total} , Total: {round(total, 2)}, Rounded:{ round(total) }")
