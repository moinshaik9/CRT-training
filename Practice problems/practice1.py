
ch =65 #i A in nums +1 for all = alphabets
n = int(input("enter"))
for row in range(1,n+1):
    for col in range(row):
        print(chr(ch),end="")
        ch = ch + 1
    print()
