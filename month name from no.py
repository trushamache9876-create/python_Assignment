m = int(input("Enter month number 1-12: "))
months = ["January","February","March","April","May","June",
          "July","August","September","October","November","December"]
print(months[m-1] if 1 <= m <= 12 else "Invalid month")
