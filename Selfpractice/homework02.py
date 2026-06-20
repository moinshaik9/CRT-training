
n = int(input())
arr = list(map(int, input().split()))
k, x = map(int, input().split())

arr.sort()

while len(arr) > k:
    if abs(arr[0] - x) > abs(arr[-1] - x):
        arr.pop(0)
    else:
        arr.pop()

print(*arr)