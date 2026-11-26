text = input("Enter a string: ")
substring = input("Enter the substring: ")
if text.endswith(substring):
    print("The string ends with the given substring.")
else:
    print("The string does not ends with the given substring.")