
# arr = [1,4,20,3,10,5]
# target = eval(input("enter target value"))
# found = False
# for i in range(len(arr)):
#     current_sum = 0
#     for j in range(i,len(arr)):
#         current_sum= current_sum+arr[j]
#         if current_sum == target:
#             found = True 
#             break
#     if found:
#             print(arr[i:j+1])
#             if found:                break
'''
find the length longest continuos subarray that contains no repeating elements
input :[1,23,1,2,3,4]
output:4
example:sbstring
input:["abcabcbb"]
output:4
in brute force approach we can use two loops and check for each substring if it contains repeating characters or not and find the length of longest substring without repeating characters
'''
