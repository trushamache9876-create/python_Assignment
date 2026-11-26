# Program to print menu-based food selection using match case
print("---- Food Menu ----")
print("1. Pizza    - Rs. 250")
print("2. Burger   - Rs. 120") 
print("3. Pasta    - Rs. 180")
print("4. Dosa     - Rs. 100")
print("5. Biryani  - Rs. 220")

choice = int(input("Enter your choice 1-5: "))

match choice:
    case 1:
        food = "Pizza"
        price = 250
    case 2:
        food = "Burger"
        price = 120
    case 3:
        food = "Pasta"
        price = 180
    case 4:
        food = "Dosa"
        price = 100
    case 5:
        food = "Biryani"
        price = 220
    case _:
        food = "Invalid"
        price = 0

if food != "Invalid":
    print("\n--- Order Details ---")
    print("You selected:", food)
    print("Price: Rs.", price)
else:
    print("\nInvalid choice. Please select from 1 to 5")