'''
  subarray means contiguous part of an array
  example:
  arr = [1,2,3,4]
  subarrays:
  [1]
  [2]
  [3]
  [4]
  [1,2]
  [2,3]
  [3,4]
  [1,2,3]
  [2,3,4]
  [1,2,3,4]
  
  subarray needs to be contunity
  sub sequence does not need to be contunity
  example:
  arr = [1,2,3,4]
  subsequence:
  [1]
  [2]
  [3]
  [4]
  [1,2]
  [1,3]
  [1,4]
  [2,3]
  [2,4]
  [3,4]
  [1,2,3]
  [1,2,4]
  [1,3,4]
  [2,3,4]
  [1,2,3,4]
  
  problem:
  a = [2,1,5,1,3,2]
  k = 3
  1. 2 1 5-->7
  2. 1 5 1-->7
  3. 5 1 3-->9
  4. 1 3 2-->6
  output: 9
  approach:
  1. brute force: O(n^2)
  without using function code '''

a = [2,1,5,1,3,2]
k = 3
max_sum=0

for i in range(len(a)-k):
    #6-3+1-->4#0 1 2 3
    current_sum = 0
    #inner -->adding the elements
    b =[]
    for j in range(i,i+k):#0 1 2
                            #j=2
        current_sum += a[j]
        max_sum = max(max_sum,current_sum)
        b.append(a[j])
    print(b)
print(max_sum)
  

