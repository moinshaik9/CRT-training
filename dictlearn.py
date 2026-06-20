text = 'banana apple pineapple strawberry apple banana'
freq = {}
for word in text.split():
    if word in freq:
        freq[word] +=1
    else:
        freq[word]=1
print(freq)
        