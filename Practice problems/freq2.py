n = eval(input("enter number of elements: "))
a = list(map(eval,input().split()))
freq = {}
key = eval(input("enter element to find frequency: "))
for i in a:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1
print(freq[key])