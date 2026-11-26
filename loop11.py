num = int(input("Enter a number: "))

num = abs(num)  # Convert negative number to positive

if num == 0:
    count = 1
else:
    count = 0
    while num > 0:
        num = num // 10
        count += 1

print("Number of digits =", count)