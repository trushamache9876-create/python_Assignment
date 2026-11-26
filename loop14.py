# Print Fibonacci series up to n terms

n = int(input("Enter the number of terms: "))

a = 0
b = 1

print("Fibonacci Series:")

count = 0
while count < n:
    print(a, end=" ")
    c = a + b
    a = b
    b = c
    count += 1