text = input("Enter a string: ")
substring = input("Enter the substring: ")
if text.startswith(substring):
    print("The string starts with the given substring.")
else:
    print("The string does not start with the given substring.")