
arr = [1,4,20,3,10,5]
k =3
max =0
for i in range(len(arr)-k+1):
    current =0
    for j in range (i,i+k):
        arr[j] = current +arr[j]
    max = max(max,current)
print(max)
 