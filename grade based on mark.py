marks = float(input("Enter marks: "))
if marks >= 90: grade = 'A'
elif marks >= 75: grade = 'B'
elif marks >= 40: grade = 'C'
else: grade = 'Fail'
print(f"Grade: {grade}")
