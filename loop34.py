text = "madam"

reverse = ""

for ch in text:
    reverse = ch + reverse

if text == reverse:
    print(text, "is a palindrome")
else:
    print(text, "is not a palindrome")