a, b, c = map(float, input("Enter 3 sides: ").split())
if a == b == c: print("Equilateral")
elif a == b or b == c or a == c: print("Isosceles")
else: print("Scalene")