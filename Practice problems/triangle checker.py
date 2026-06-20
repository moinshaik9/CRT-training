
num1= input("Enter the first number: ")
num2= input("Enter the second number: ")
num3= input("Enter the third number: ")

if num1 == num2 or num2 == num3 or num3 == num1:
    
    print('it is an isosceles triangle')
elif num1 == num2 and num2 == num3:
    print('it is an equilateral triangle')
else:
    print('it is a scalene triangle')
    
    
    #explanation of the code
    # we are taking 3 numbers as input from the user and storing them in variables num1, num2 and num3
    # we are using if-elif-else ladder to compare the numbers and find the type
    #psudo code:
    '''take 3 numbers as input from the user
IF num1 is equal to num2 or num2 is equal to num3 or num3 is equal to num1:
    print it is an isosceles triangle
ELIF num1 is equal to num2 and num2 is equal to num3:
    print it is an equilateral triangle
ELSE:
    print it is a scalene triangle
'''
