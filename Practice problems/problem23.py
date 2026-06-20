'''

lists

print the elements greater than previous element
input :2 5 3 8 6
5>2 yes
3>5 no
8>3 yes
6>8 no
output:5 8'''
n=int(input("enter number"))
a = list(map(int,input("enter list numbers").split()))
c=[]         
i=0                                 # 2 5 3 8 7
for i in range(1,n):                # 0 1 2 3 4
    if a[i]>a[i-1]:
        b =True
    else:
        b = False
    c.append(b)
print(c)
        
        



