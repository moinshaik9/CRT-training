
#divisible by 5
num = int(input("enter a year"))
if num % 4 or 400 == 0:
    print(" it is a leap year")
elif num % 100 != 0:
    print("it is  a leap year")
else:
    print("it is  not a leap year")  
    