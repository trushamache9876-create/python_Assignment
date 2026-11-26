#Write a program to check salary bonus based on years of service.
salary = float(input("Enter Salary: "))
years = int(input("Enter Years of Service: "))

if years >= 5:
    bonus = salary * 0.05
    total_salary = salary + bonus
    print("Bonus =", bonus)
    print("Total Salary =", total_salary)
else:
    print("No Bonus")
    print("Total Salary =", salary)
