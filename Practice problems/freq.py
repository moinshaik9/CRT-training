'''
count the vowels in string:

s = "anand"
vowels = a,i

'''
'''
count = 0
s  = input("enter some string:")
for i in range(len(s)):
    if i == "aeiou":
        count = count+1

'''
string = input("Enter a string: ")

count = 0
for char in string:
    if char.lower() in "aeiou":
        count += 1

print("Number of vowels:", count)


