
'''print multiples of 3
input:[3,5,9,12,14]
output:[3,9,12]
'''

n= int(input("enter number"))
a = list(map(int,input("enter list numbers").split()))
count = 0
s=[]
for i in a:
    if i%3==0:
        count +=1
        s.append(i)
print(s)            
        
print(count)
