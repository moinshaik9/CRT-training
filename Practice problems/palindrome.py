#palindrome
name = str(input("enter string"))
reversed = ""
for ch in range(len(name)-1,-1,-1):
    reverse = reverse + name[ch]
if name == reverse:
    print("palindrome")
else:    print("not palindrome")    
