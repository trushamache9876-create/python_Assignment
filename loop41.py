for i in range(1, 101):
    cube_root = round(i ** (1/3))
    
    if cube_root ** 3 == i:
        print(i)