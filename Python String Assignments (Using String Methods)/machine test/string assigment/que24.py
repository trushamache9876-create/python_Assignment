#24. Extract only digits from a string.
string = input("Enter a string: ")
digits = ""
for char in string:
    if char.isdigit():
        digits += char
print("Digits in the string are:", digits)