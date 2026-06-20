'''
problem -1: sum of the elements

a = [1,2,3,4,]
total = 0
for i in a:
    total += i
print(total)
#time complexity :0(n)
'''
'''
problem-2:find the maximum element
         first assume max = b[0]
                  |
         traverse over the list
                  |
       compare max with remaining elemments
                  |
          update the max
                  |
             print(max)                      


b = [10,50,90,40]
max = b[0]


for i in b:
    if i > max:
        max = i
print(max)
     
'''
'''
problem-3:find the even numbers in a list



f = [1,2,3,4,5,6,7,8,9]
count = 0


for i in f:
    if i % 2 == 0:
        count += 1
    print(count)
'''
'''
problem-4::reverse your list

a = [1,2,3,4]
print(a[::-1])
'''
'''
problem-5:remove the duplicates
input:[5,6,1,7,7,8]
output:[5,6,1,7,8]


a = [5,6,1,7,7,8]

result=[]
for i in a:
    if i not in result:
        result.append(i)
print(result)
'''
'''
# problem -6:find the second largest number in a list
a=[10,40,80,90,30]
largest = float('-inf')
second_largest=float('inf')
for num in a:
 
   if num>largest:
    second_largest=largest
    largest = num
   elif num>second_largest and num != largest:
    second_largest = num
print(largest)
print(second_largest)



'''

# problem -7:check if list is sorted
'''
a = [1,2,3,4,5]
is_sorted = True
for i in range(len(a)-1):
    if a[i] > a[i+1]:
        is_sorted=False
        break
print(is_sorted)
'''

#problem -8:
'''
# find the largest odd number:
# example:
# input:[1,2,4,6,9]
#output:9
a = [1,2,4,6,9]
max = 0
for i in a:
 if i % 2 != 0:
    max<i
    max = i
print(i)
'''
#problem-9:
'''
# create a list of squares
a = [1,2,3,4]
b=[]
for i in a:
    b.append(i*i)
print(b)
'''
    
# check weather the given exit in the list
'''
b = [10,20,30,40]
key = 30
found = False
for i in b:
    if i == key:
        found = True
        break
if found:
        print("element is found")
else:
        print("element is not found")
    
'''
#problem - 10
#find the common element in both the list
# a=[1,2,3,4,5]
# b=[3,4,5,6,7]
# a = [1,2,3,4,5]
# b = [3,4,5,6,7]
# c=0
# for i in a:
#     for j in b:
#        if i==j:
#            c=i
# print(c)
#problem -11
#swap the first and last elements in a list
#input:[1,2,3,4,5]
#output:[5,2,3,4,1]
'''
a = [1,2,3,4,5]
a[0],a[-1]=a[-1],a[0]
print(a)
     '''
# problem -12
# find the maximum in a tuple
# t=(10,20,30,40)  
# output = 40
'''
t = (10,20,30,40)
max = 0
for i in t:
    if max > i:
        max = max+i
print(i)            
'''
#  problem --13
# convert tuple into the list

# problem -14
# find the avg of the numbers in a list
#note:take the input from the user in a list
'''
a=int(input())
b=list(map(int,input().split()))
total = 0
for i in b:
        total +=i
        average=total/a
        print(average)
'''
#problem -14
#find all the odd numbers in a list
# note:take the list as input from user
'''
n = int(input())
a=list(map(int,input().split()))
for i in a:
 if i % 2 != 0:
    print(i)
'''
#problem -15
#find the sum of the digits of each element in a list
#example:
#input:[10,20,30,44]
#output:[1,2,3,8]
# general:123--->1+2+3:6
'''
a = [1,2,3]
sum=0
for i in a:
    sum += i
print(sum)
'''
# n = int(input())
# a=list(map(int,input().split()))

# for num in a:

#     temp = num
#     digit_sum = 0
#     while temp > 0:
#         digit_sum = digit_sum+temp % 10
#         temp = temp//10
# print(digit_sum) #problem-16
'''
a = [1,2,3,4]
l=[]
for i in a:
    if i%2 == 0:
        l.append(i)
print(min(l))
'''
#problem -17
# find the number  
#input:[1,2,3,4,5]
#avg=3
#output:2
'''
a = [1, 2, 3, 4, 5,6]

avg = sum(a) / len(a)

count = 0
for i in a:
    if i > avg:
        count += 1

print("Average =", avg)
print("Count =", count)
'''
#problem-18
#find the difference largest and smallest number in a list
'''
a = [10, 5, 25, 8, 15]

largest = smallest = a[0]

for num in a:
    if num > largest:
        largest = num
    if num < smallest:
        smallest = num

difference = largest - smallest

print("Difference:", difference)
'''
#problem -20
#count the numbers ending with 5
#example:
#input:[25,33,44,65]
#output:2
'''
nums = [25, 33, 44, 65]

count = 0
for n in nums:
    if n % 10 == 5:
        count += 1

print(count)
'''
#problem -21
#replace the negative numbers with zeros
#example:
#input:[1,-2,8,5,-7]
#output:[1,0,8,5,0]
'''
nums = [1, -2, 8, 5, -7]

for i in range(len(nums)):
    if nums[i] < 0:
        nums[i] = 0

print(nums)
#problem:22
#product of all the elements in a 
nums = [1, 2, 8, 5, 7]

product = 1
for num in nums:
    product *= num

print(product)
'''
#problem-23
# print the elements greater
# than previous element
#input:2 5 3 8 6
'''
n = int(input())
arr = list(map(int,input().split()))
for i in range(1,n):
    if arr[i]>arr[i-1]:

     print(arr[i])
   '''
# problem-24
# count the multiples of 3
'''
n = int(input())
a = list(map(int,input().split()))
count=0
for i in a:
    if i%3 == 0:
        count += 1
print(count)  
'''
# problem -25
# find the absolute diff b/w
# first and last element in a list
#input:[10,25,-30,-40]
#output:10-(-40)

#problem -26
#print the unique elements:
#elements which appears only once
#input:[1,2,2,3,4,4]
#output:[1,3]
'''
n = int(input())
a = list(map(int, input().split()))

for i in a:
    if a.count(i) == 1:
        print(i,end="")
'''
#problem-26
#move all the negative numbers to the left
#given a list of integers,move all negative to the beginning of the list
#note:maintain the order
#example:
#input:[1,-2,3,-4,5]
#output:[-2,-4,1,3,5]
'''
n = int(input())
a = list(map(int, input().split()))
negaitive=[]
positive=[]
for i in a:
    if i < 0:
        negaitive.append(i)
    else:
        positive.append(i)
result=negaitive+positive
print(*result)    
'''
#problem-27
#find the frequency of element
#example:
#input:[1,2,2,3,3,3,]
# output:[1,2,3]
'''
n = int(input())
a = list(map(int, input().split()))
freq= {}
for i in a:
    if i in freq:
        freq[i]=freq[i]+1
    else:
        freq[i]=1
for key in freq:
    print(freq[key],end="")

'''
#problem-28
#rotate list by k position
# give a list and k integers,rotate the list to the left by k positions
# example:
# input:[1,2,3,4,5]
# k = 2
# output:[3,4,5,1,2]
'''
n = int(input())
arr = list(map(int, input().split()))
k=int(input())
k %= n
rotated = arr[-k:] + arr[:-k] if k !=0 else arr
print(*rotated)
'''
# alterative method
'''
# n = int(input())
# a = list(map(int, input().split()))
# for i in range(n):
#     first = a.pop(0)
#     a.append(0)
#     print(*a)
'''

# operations
# swaping 
# move towards the center
# arr = [1,2,3,5,7,10,11,15]
#              L R
# L<R
# example:
# sum of any two digits should be equal
# arr = [1,2,3,5,7,10,11,15]
#1+2-->3
# 1+3-->4
# 1+5-->6
#1+7-->8
#1+10-->11
#1+11-->12
#1+15-->16
'''
n = 5
a = [1,2,3,5,7,10,11,15]
target=15
num=len(a)
for i in range(n):
    for j in range(i+1,n):
     num = a[i]+a[j]
    if num == target:
        print("paid found:",a[i],a[j])
else:
    print("not found")
    '''
    #alterative method
# a=[1,2,3,5,7,10,11,15]
#    0 1 2 3 4  5 6 7
#    L              R
#               = 1+15=16 > target
#                    R
#               = 14 < target
#               L++
#               1+11=12 < Target
#               2+11=13 < target
#               3+11=14 < target
#               5+10=16 == target
#                 a[L]+a[R]
# num = a[L]+a[R]
# target = 15
'''
arr = [1, 2, 3, 5, 7, 10, 11, 15]
target = 15

left = 0
right = len(arr) - 1

while left < right:
    s = arr[left] + arr[right]

    if s == target:
        print(arr[left], arr[right])
        break
    elif s < target:
        left += 1     
    else:
        right -= 1
'''
#problem:32 revese an list
#note:two pointers approach
# example:
#input:[1,2,3,4,5]
#output:[5,4,3,2,1]
'''
arr = [1, 2, 3, 4, 5]
left = 0
right = len(arr) - 1
while left < right:
    arr[left], arr[right] = arr[right], arr[left]
    left += 1
    right -= 1
print(arr)
'''
#problem--33
#check an array is palindrome using two pointers
arr = [1, 2, 3, 2, 1]

left = 0
right = len(arr) - 1

is_palindrome = True

while left < right:
    if arr[left] != arr[right]:
        is_palindrome = False
        break

    left += 1
    right -= 1

print(is_palindrome)