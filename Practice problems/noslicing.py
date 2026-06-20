#reverse a string without slicing
name = str(input("enter string"))
for ch in range(len(name)-1,-1,-1):
    print(name[ch],end="")
