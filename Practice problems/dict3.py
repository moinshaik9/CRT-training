a = [1,1,1,2,2,2,3,3]
k = 3
freq = {}
for i in a:
    if i in freq:
        freq[i]+=1
    else:
        freq[i]=1
#sortnby the frequency descending      
result =sorted(freq,key=freq.get,reverse=True)
print(result[:k])