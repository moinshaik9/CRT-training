#binary stair pettern 

for row in range(1, 6):
    for col in range(row):
        if col % 2 != 0:
            print("0", end="")
        else:
            print("1", end="")
    print()

