'''problem statement

given an integer array arr of n,
find the count of elements whose value is greater than all of its prior elements.
the first element is always considered in the count



example

input: arr ={7,4,8,2,9}
output = 3

explanation : 7(first element)
8 (>7), and 9 (>8,>7>4>2)'''

n = eval(input())
arr = list(map(int,input().split()))
count =1
max_element = arr[0]
for i in range (1,n):
    if arr[i] > max_element:
        count =+1
        max_element = arr[i]
    print(count)       
        
