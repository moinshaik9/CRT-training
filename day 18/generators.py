# ''' Youtube : doesent loads whole video 
# loads by :
# when needed 

# simply generators work in same format
# '''
# list = [1,2,3,4,5]
# nums = [i for i in range(10000000)]

    
''' generators :
produses one value at a time
only when it is needed
saves memory
Yield  is a keyword
it pauses the function and remembers the state 
return : ends function 
yield : pauses function '''

#example for generators
# def numbers():
#     yield 1
#     yield 2
#     yield 3
# x = numbers()
# print(x)
# print(next(x)) 
# print(next(x))
# print(next(x))#indentation copncentrate



#RESUME AND PAUSE 


# def numbers():
#      yield 1
#      yield 2
#      yield 3
# for i in numbers():
#     print(i)
#      #for loop uses iter() and next() internally
     
def even_numbers(limit):
    num = 2
    while num <=limit:
        yield num
        num +=2
e = even_numbers(10)
for i in e:
    print(i)
    
    