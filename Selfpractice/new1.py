#sliding window.......... target = eval(input("enter target value"))
# arr = [1,4,20,3,10,5]
# left =0 
# current_sum = 0
# for right in range(len(arr)):
#     current_sum = current_sum + arr[right]
#     while current_sum > target and left <= right:
#         current_sum = current_sum - arr[left]
#         left = left+1
#     if current_sum == target:
#         print(arr[left:right+1])
#         break


#problem  3
#find the longest continuous subarray that contains no repeating characters
arr = [1,2,3,1,2,3,4]
target = eval(input("enter target value"))
left = 0

