n = int(input())
nums = list(map(int, input().split()))
k = int(input())

# Prefix Sum
prefix = [0] * (n + 1)
for i in range(n):
    prefix[i + 1] = prefix[i] + nums[i]

# Window sums
m = n - k + 1
window = [0] * m

for i in range(m):
    window[i] = prefix[i + k] - prefix[i]

# Best left index
left = [0] * m
best = 0

for i in range(m):
    if window[i] > window[best]:
        best = i
    left[i] = best

# Best right index
right = [0] * m
best = m - 1

for i in range(m - 1, -1, -1):
    if window[i] >= window[best]:
        best = i
    right[i] = best

# Find answer
max_sum = 0
ans = [0, 0, 0]

for mid in range(k, m - k):
    l = left[mid - k]
    r = right[mid + k]

    total = window[l] + window[mid] + window[r]

    if total > max_sum:
        max_sum = total
        ans = [l, mid, r]

print(ans[0], ans[1], ans[2])