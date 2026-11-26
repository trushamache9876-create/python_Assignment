# Program to print Fibonacci series up to n terms
n = int(input("Enter number of terms: "))

a = 0
b = 1

print("\nFibonacci Series:")
if n <= 0:
    print("Please enter a positive number")
elif n == 1:
    print(a)
else:
    for i in range(n):
        print(a, end=" ")
        c = a + b
        a = b
        b = c
        