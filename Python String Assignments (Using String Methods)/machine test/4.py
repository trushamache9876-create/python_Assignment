# Program to print weekday name using match case
day = int(input("Enter day number 1-7: "))

match day:
    case 1:
        weekday = "Monday"
    case 2:
        weekday = "Tuesday"
    case 3:
        weekday = "Wednesday"
    case 4:
        weekday = "Thursday"
    case 5:
        weekday = "Friday"
    case 6:
        weekday = "Saturday"
    case 7:
        weekday = "Sunday"
    case _:
        weekday = "Invalid day number"

print("\n--- Result ---")
print("Day:", weekday)