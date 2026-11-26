ch = input("Enter a character: ")
if len(ch) == 1 and ch.isalpha():
    print("Uppercase" if ch.isupper() else "Lowercase")
else: print("Not an alphabet")