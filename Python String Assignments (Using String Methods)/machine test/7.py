# Program to print perfect cubes between 1 and 100
print("Perfect cubes between 1 and 100 are:")

for i in range(1, 100):
    cube = i * i * i
    if cube <= 100:
        print(cube, end=" ")
    else:
        break