'''
x = 10
print(x+1) # this will print 11 
x = 10
x = x + 1
print(x)

x = x - 1
x -=1
print(x)
y = 13

y = y + 5
y +=5
print(y)

s = 10

if s == 10:
    pass

print(s == 10)
print(s>20)


#logical operators

age =20
has_id = True
print(age>=20 and has_id)


#logical or 

print(True or False)

#not operator

print(not True)

#write a program using logical operators
#1.should have id 
#2.hall ticket
#print enter the exam hall

id = input("enter the value")
ht = input("enter the hall ticket")
if (id == "yes" and ht == "yes"):
    print("your allowed")
else:
    print("you not allowed")    
'''
#explaination of the code
# we are taking input from the user for id and hall ticket and storing it in variables id and ht respectively
# then we are using an if statement to check if both id and hall ticket are "yes        
# if both conditions are true, we print "your allowed"
# otherwise, we print "you not allowed"     

#Bitwise Operators:

'''
computer understands only 0 and 1


performs operations bit by bit
it compares bit bybit and gives the result 


Operator | name 
&        |    bitwise and
|        |    bitwise or
^        |    bitwise xor
~        |    bitwise not
<<       |    left shift
>>           right shift
 '''

