'''find difference between first element and last element of list'''
n=int(input())
a =list(map(int,input().split()))
count = 0
for i in a:
    if a.count(i) == 1:
        print(i,end = " ")