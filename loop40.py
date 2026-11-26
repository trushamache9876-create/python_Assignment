# Print numbers which are perfect squares between 1 and 100.

for i in range(1, 101):
    if i ** 0.5 == int(i ** 0.5):
        print(i)