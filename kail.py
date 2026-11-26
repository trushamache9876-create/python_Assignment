print("===== PASSWORD STRENGTH CHECKER =====")
password = input("Enter your password: ")

has_upper = False
has_lower = False
has_digit = False
has_special = False

length=len(password)
for ch in password:
    if ch.isupper():
        has_upper = True
    elif ch.islower():
        has_lower=True
    elif ch.isdigit():
        has_digit = True
    elif not ch.isalnum():
        has_special=True
score=0
if length>=8:
    score+=1
if has_upper:
    score+=1
if has_lower:
    score+=1
if has_digit:
    score+=1
if has_special:
    score+=1

    print("length",length)
    print("has uppercase",has_upper)
    print("has lowercase",has_lower)
    print("has digit",has_digit)
    print("has special ",has_special)
    
    if score<=2:
        print("password strength:WEAK")
        print("suggestion:use 8+ characters,uppercase,lowecase,digit,special")
    elif score ==3 or score ==4:
        print("password strength:MEDIUM")
        print("suggestion:add more chracter types to make it strong")
    else:
        print("password strength:STRONG")
        
