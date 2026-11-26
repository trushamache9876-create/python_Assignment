amt = float(input("Enter total amount: "))
if amt >= 5000: discount = 0.20 * amt
elif amt >= 2000: discount = 0.10 * amt
else: discount = 0
print(f"Discount: {discount}, Final: {amt - discount}")
