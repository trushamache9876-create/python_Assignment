# Program to check exam result based on percentage
marks = float(input("Enter your percentage: "))

if marks >= 75:
    result = "Distinction"
elif marks >= 60:
    result = "First Class"
elif marks >= 40:
    result = "Pass"
else:
    result = "Fail"

print("\n--- Exam Result ---")
print("Your Percentage:", marks, "%")
print("Result:", result)
