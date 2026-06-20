
#Bitwise&
#1 only if both bits are 1 then the result is 1 otherwise 0

'''
A B  A&B
0 0   0
0 1   0
1 0   0 
1 1   1'''
#5---> 0 1 0 1
#3---> 0 0 1 1
#&---> 0 0 0 1 ---> 1

# example print(5&3)
# example print(6&2)
'''
#Bitwise OR |'''
#if any of the bit is 1 then the result is 1 otherwise 0
'''
A B A|B
0 0 0
0 1 1
1 0 1
1 1 1'''

#example:
'''5---> 0 1 0 1
3---> 0 0 1 1
|---> 0 1 1 1 ---> 7'''
#print(5|3)

#print(12|4)
'''
Bitwise XOR ^
if both bits are different then the result is 1 otherwise 0
#example:
A B A^B
0 0 0
0 1 1
1 0 1
1 1 0'''
#print(6^2)
#6---> 0 1 1 0
#2---> 0 0 1 0
#^---> 0 1 0 0 ---> 4

#swap the numbers without using a 3rd variable
'''a = 5   b = 3
a = a+b
b = a-b
a = a-b
print(a,b)'''
#explanation of the code
# we are using the XOR operator to swap the values of a and b without using a third variable
# initially, a is 5 and b is 3
# in the first step, we perform a XOR b and store the result back in a
# now a holds the value of 6 (0 1 1 0)
# in the second step, we perform a XOR b again and store the result back in b
# now b holds the value of 5 (0 1 0 1)  
# in the third step, we perform a XOR b again and store the result back in a
# now a holds the value of 3 (0 0 1 1)  

#perform bitwise operations using XOR operator
a = 5   # 0 1 0 1
b = 3   # 0 0 1 1
a = a^b  # a now holds the value of 6 (0 1 1 0)
b = a^b  # b now holds the value of 5 (0 1  0 1)    
a = a^b  # a now holds the value of 3 (0 0 1 1)
print(a,b)

#what happened above code
# we are using the XOR operator to swap the values of a and b without using a third variable
# initially, a is 5 and b is 3
# in the first step, we perform a XOR b and store the result back in a
# now a holds the value of 6 (0 1 1 0)
# in the second step, we perform a XOR b again and store the result back in b
# now b holds the value of 5 (0 1 0 1)
# in the third step, we perform a XOR b again and store the result back in a
# now a holds the value of 3 (0 0 1 1)
