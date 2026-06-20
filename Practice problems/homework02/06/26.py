'''Problem: Pair Frequency Match

Given an array of N integers and a target value K,

4 find the number of unique pairs (i, j) such that:

5 i<j

6 arr[i] + arr[j] = K

7 A pair is considered unique based on values, not indices.

8 Input Format

9 First line contains integer N.

10 Second line contains N space-separated integers.

11 Third line contains integer K.

12 Output Format

13 Print the count of unique pairs whose sum equals K.

'''

#code:
arr = list(map(int, input("enter numbers:").split()))
K = int(input('Enter target value K: '))
unique_pairs = set()
for i in range(len(arr)):
    for j in range(i + 1, len(arr)):
        if arr[i] + arr[j] == K:
            pair = tuple(sorted((arr[i], arr[j])))
            unique_pairs.add(pair)
            print(len(unique_pairs))
print("Unique pairs that sum to K:", unique_pairs)
            
