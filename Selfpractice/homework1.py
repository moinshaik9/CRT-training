n = int(input("enter the number:"))

for row in range(n):
    
    
    for space in range(row):
        print(" ", end="")
    
    for col in range(n - row):
        
        
        if row == 0 or col == 0 or col == (n - row - 1):
            print("* ", end="")
        else:
            print("  ", end="")
    
    print()