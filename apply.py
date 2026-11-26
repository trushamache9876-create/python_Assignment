age = int(input("Enter age: "))
income = float(input("Enter monthly income: "))
print("Can apply" if age >= 21 and income >= 25000 else "Cannot apply")
