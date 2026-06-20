'''Problem Statement: Given a list of integers, find the sum of all elements in the list.
Input Format:
First line contains integer N
Second line contains N space-separated integers
Output Format: Print the sum of elements.
Constraints: 1 ≤ N ≤ 100
Sample Input:
5
1 2 3 4 5'''

N = eval(input("enter number of elements:   "))
a = list(map(eval,input().split()))
sum = 0
for i in a:
    sum += i
print(sum)
    