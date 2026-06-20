
# zigzag number wave
for row in range(1, 6): #1 is starting lane and 6 is ending lane of code
    for col in range(1, row + 1): #inner loop
    
        if row % 2 != 0: #if the row number is odd then print the  number
            print(col, end="")
        else:
            print(row - col + 1, end="") #logic for even row number
    print()
    