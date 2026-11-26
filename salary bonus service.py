salary = float(input("Enter salary: "))
years = int(input("Enter years of service: "))
bonus = salary * 0.10 if years > 5 else salary * 0.05
print(f"Bonus: {bonus}")