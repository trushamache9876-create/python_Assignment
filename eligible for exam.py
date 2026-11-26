att = float(input("Enter attendance %: "))
marks = float(input("Enter marks: "))
print("Eligible" if att >= 75 and marks >= 40 else "Not eligible")